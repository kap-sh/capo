"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#Filter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.event_pattern
    import capo_eventbridgev2.types.filter_scope


class Filter(TypedDict, closed=True):
    pattern: "capo_eventbridgev2.types.event_pattern.EventPattern"
    """<p>An event pattern, as a JSON string, that selects which events match.</p>"""
    scope: "capo_eventbridgev2.types.filter_scope.FilterScope"
    """<p>Scope of a filter pattern within a FilterConfiguration.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Filter) -> dict:
    out: dict = {}
    out["Pattern"] = value["pattern"]
    import capo_eventbridgev2.types.filter_scope

    out["Scope"] = capo_eventbridgev2.types.filter_scope._serialize_cbor(value["scope"])
    return out


def _deserialize_cbor(data: dict) -> Filter:
    out: Filter = {}  # type: ignore[typeddict-item]
    if data.get("Pattern") is not None:
        out["pattern"] = data["Pattern"]
    else:
        out["pattern"] = ""
    if data.get("Scope") is not None:
        import capo_eventbridgev2.types.filter_scope

        out["scope"] = capo_eventbridgev2.types.filter_scope._deserialize_cbor(
            data["Scope"]
        )
    else:
        import typing

        out["scope"] = typing.cast(
            "capo_eventbridgev2.types.filter_scope.FilterScope", ""
        )
    return out


def _redact_sensitive(value: Filter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "pattern" in value:
        out["pattern"] = "*** Sensitive Data Redacted ***"
    return out
