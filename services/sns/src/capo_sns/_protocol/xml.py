"""Shared XML protocol runtime.

Hand-written, not regenerated. Holds re-exports of
``xml.etree.ElementTree`` primitives generated code depends on, and
helpers for finding the error in an XML error response.
"""

from xml.etree.ElementTree import Element, SubElement, tostring
from xml.etree.ElementTree import fromstring as _fromstring


def fromstring(text: str | bytes) -> Element:
    """Parse XML and strip namespaces so generated ``el.find("Tag")`` and
    ``el.get("attr")`` lookups match. AWS restXml responses use a default
    namespace which ElementTree otherwise qualifies onto every tag as
    ``{ns}Tag``; prefixed attributes (e.g. ``xsi:type``) get the same
    treatment on their keys."""
    root = _fromstring(text)
    for el in root.iter():
        if el.tag.startswith("{"):
            el.tag = el.tag.rpartition("}")[2]
        if any(key.startswith("{") for key in el.attrib):
            el.attrib = {
                key.rpartition("}")[2]: value for key, value in el.attrib.items()
            }
    return root


def find_error_element(root: Element) -> Element:
    """Return the element holding the error structure's members.

    Handles the three XML error envelopes: a bare ``<Error>`` root
    (restXml with ``noErrorWrapping``), an ``<ErrorResponse><Error>``
    wrapper (restXml/awsQuery), and the ec2Query
    ``<Response><Errors><Error>`` envelope. Falls back to ``root``
    when no ``<Error>`` element is found.
    """
    if root.tag.endswith("Error"):
        return root
    for path in ("Error", "Errors/Error"):
        err = root.find(path)
        if err is not None:
            return err
    return root


def parse_error_metadata(root: Element) -> tuple[str | None, str | None]:
    """Return ``(code, message)`` from an XML error envelope.

    Accepts any envelope understood by :func:`find_error_element`.
    Missing children yield ``None``.
    """
    err = find_error_element(root)
    code_el = err.find("Code")
    msg_el = err.find("Message")
    code = code_el.text if code_el is not None else None
    message = msg_el.text if msg_el is not None else None
    return code, message


def is_xml_error_body(body: bytes) -> bool:
    """Whether a 2xx response body is really an XML error document.

    S3 answers CopyObject, UploadPartCopy and CompleteMultipartUpload
    with ``200 OK`` before the operation finishes; a failure after that
    point is reported as an ``<Error>`` body (or an empty body) on the
    200 response. Official SDKs check the body for exactly these
    operations.
    """
    if not body:
        return True
    return fromstring(body).tag == "Error"


__all__ = [
    "Element",
    "SubElement",
    "find_error_element",
    "fromstring",
    "is_xml_error_body",
    "parse_error_metadata",
    "tostring",
]
