"""Endpoint rule-set runtime — hand-written helpers shared by every generated
``_endpoint_rule_set.py``.  Pure, no third-party deps.

Functions mirror the Smithy rules-engine standard library:
https://smithy.io/2.0/additional-specs/rules-engine/standard-library.html
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any, TypedDict
from urllib.parse import quote, urlsplit


@dataclass(frozen=True, slots=True)
class Endpoint:
    """Resolved endpoint returned by ``resolve()``.

    Mirrors the rules-engine *Endpoint object*: a ``url`` plus optional
    ``properties`` (arbitrary document values) and ``headers`` (multi-value
    map of header name to list of values).

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/specification.html#endpoint-object
    """

    url: str
    properties: dict[str, Any] = field(default_factory=dict)
    headers: dict[str, list[str]] = field(default_factory=dict)


class EndpointError(Exception):
    """Raised when no endpoint rule matches or an ``error`` rule fires.

    Corresponds to the rules-engine *error rule*: terminates evaluation
    with a diagnostic message produced by the rule set.

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/specification.html#error-rule
    """


_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)(?:#([A-Za-z0-9_.\[\]]+))?\}")


def interpolate(template: str, params: object, locals_: dict[str, Any]) -> str:
    """Expand a rules-engine *template string*.

    Substitutes ``{Name}`` and ``{Name#path.subpath}`` references inside
    ``template``. Names resolve against ``locals_`` first (variables bound
    by ``assign`` conditions), then against ``params`` attributes (any
    object with attribute access — a dataclass, plain class, etc.; not a
    dict).
    ``#path`` segments walk the resolved value via :func:`get_attr`.

    Raises :class:`EndpointError` if a referenced name resolves to ``None``.

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/specification.html#template-strings
    """

    def replace(match: re.Match[str]) -> str:
        name, path = match.group(1), match.group(2)

        if name in locals_:
            value = locals_[name]
        elif hasattr(params, name):
            value = getattr(params, name)
        else:
            raise EndpointError(f"interpolate: unknown reference '{name}'")

        if value is None:
            raise EndpointError(f"interpolate: '{name}' is None")

        if path:
            value = get_attr(value, path)

        if value is None:
            raise EndpointError(f"interpolate: '{name}#{path}' is None")

        if isinstance(value, bool):
            return "true" if value else "false"
        return str(value)

    return _PLACEHOLDER.sub(replace, template)


_SEGMENT_RE = re.compile(r"([A-Za-z_][A-Za-z0-9_]*|\[-?\d+\])")


def get_attr(value: Mapping[str, object] | list[str], path: str) -> object:
    """Rules-engine ``getAttr`` — index into a value by a dotted/bracketed path.

    Walks segments like ``a.b[0].c`` against dicts (key lookup), objects
    (attribute lookup), and indexable sequences (integer index). Any missing
    key, missing attribute, out-of-range index, or non-indexable cursor
    short-circuits to ``None``.

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/standard-library.html#getattr-function
    """
    cursor: object = value
    for segment in _SEGMENT_RE.findall(path):
        if cursor is None:
            return None

        if segment.startswith("["):
            # Array index
            idx = int(segment[1:-1])
            try:
                cursor = cursor[idx]  # type: ignore
            except IndexError:
                return None
            except TypeError:
                return None
            except KeyError:
                return None
        else:
            # Field access
            if isinstance(cursor, dict):
                cursor = cursor.get(segment)
            else:
                cursor = getattr(cursor, segment, None)

    return cursor


def string_equals(a: Any, b: Any) -> bool:
    """Rules-engine ``stringEquals`` — strict string equality.

    Both operands must be Python ``str``; any non-str comparand returns
    ``False``.

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/standard-library.html#stringequals-function
    """
    return isinstance(a, str) and isinstance(b, str) and a == b


_HOST_LABEL = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?$")


def substring(value: Any, start: int, stop: int, reverse: bool) -> str | None:
    """Rules-engine ``substring`` — slice an ASCII string by ``[start, stop)``.

    Returns ``None`` when ``value`` is not a string, contains non-ASCII
    code points, or the ``start``/``stop`` indices are negative, equal,
    inverted, or past the end. When ``reverse`` is true, indices count
    from the end of the string toward the start.

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/standard-library.html#substring-function
    """
    if not isinstance(value, str):
        return None
    if not value.isascii():
        return None
    if start < 0 or stop < 0 or start >= stop:
        return None
    if stop > len(value):
        return None
    if reverse:
        n = len(value)
        return value[n - stop : n - start]
    return value[start:stop]


def is_valid_host_label(value: Any, allow_subdomains: bool) -> bool:
    """Rules-engine ``isValidHostLabel`` — validate an RFC 1123 host label.

    A label is 1–63 chars of ``[A-Za-z0-9-]`` that does not start or end
    with a hyphen. When ``allow_subdomains`` is true, ``value`` may be a
    dot-separated sequence of such labels (every label must be valid).

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/standard-library.html#isvalidhostlabel-function
    """
    if not isinstance(value, str) or not value:
        return False
    if allow_subdomains:
        labels = value.split(".")
        return bool(labels) and all(_HOST_LABEL.match(label) for label in labels)
    return _HOST_LABEL.match(value) is not None


def uri_encode(value: str | None) -> str:
    """Rules-engine ``uriEncode`` — percent-encode per RFC 3986 §2.3.

    Every character outside the unreserved set ``A-Z a-z 0-9 - _ . ~`` is
    percent-encoded, including ``/``. Non-string input yields ``""``.

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/standard-library.html#uriencode-function
    """
    if value is None:
        return ""
    return quote(value, safe="-_.~")


class ParsedUrl(TypedDict):
    scheme: str
    authority: str
    path: str
    normalizedPath: str
    isIp: bool


def parse_url(value: str) -> ParsedUrl | None:
    """Rules-engine ``parseUrl`` — split an HTTP(S) URL into components.

    Returns a :class:`ParsedUrl` with ``scheme``, ``authority`` (host plus
    optional ``:port``), ``path``, ``normalizedPath`` (``path`` guaranteed
    to end in ``/``), and ``isIp`` (true for IPv4 dotted-quad or IPv6
    hosts). Returns ``None`` when ``value`` is not a string, the scheme is
    not ``http``/``https``, or a query/fragment is present.

    Reference:
        https://smithy.io/2.0/additional-specs/rules-engine/standard-library.html#parseurl-function
    """

    try:
        parts = urlsplit(value)

        if parts.scheme not in ("http", "https"):
            return None

        # Smithy parseUrl rejects query strings and fragments.
        if parts.query or parts.fragment:
            return None

        # urlsplit preserves the raw/encoded path.
        path = parts.path

        normalized_path = path if path.endswith("/") else f"{path}/"

        return {
            "scheme": parts.scheme,
            "authority": parts.netloc,
            "path": path,
            "normalizedPath": normalized_path,
            "isIp": _looks_like_ip(parts.hostname or ""),
        }

    except Exception:
        return None


def _looks_like_ip(host: str) -> bool:
    if not host:
        return False
    if ":" in host:  # IPv6 (urlsplit strips brackets from hostname)
        return True
    parts = host.split(".")
    return len(parts) == 4 and all(p.isdigit() for p in parts)


def add_host_prefix(
    url: str, host_prefix: str, labels: Mapping[str, str | None] | None = None
) -> str:
    """Prepend the ``hostPrefix`` of an operation's ``@endpoint`` trait to the
    host of ``url``.

    ``labels`` maps the name of each ``{label}`` in ``host_prefix`` to the
    value of the ``@hostLabel`` input member it is bound to. A value becomes
    part of the host name, so it must be a single valid host label: a missing,
    empty or malformed value raises ``EndpointError``.

    Reference:
        https://smithy.io/2.0/spec/endpoint-traits.html#client-behavior
    """
    for name, value in (labels or {}).items():
        if value is None or _HOST_LABEL.fullmatch(value) is None:
            raise EndpointError(
                f"{name} is part of the endpoint host, so it must be 1 to 63 "
                f"letters, digits or hyphens that start and end with a letter "
                f"or digit, but was {value!r}"
            )
        host_prefix = host_prefix.replace("{" + name + "}", value)
    parts = urlsplit(url)
    userinfo, at, host = parts.netloc.rpartition("@")
    return parts._replace(netloc=f"{userinfo}{at}{host_prefix}{host}").geturl()
