"""Generated from Smithy shape ``com.amazonaws.s3control#SSECFilter``."""

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement


class SSECFilter(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(value: SSECFilter, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def _deserialize_xml(el: Element) -> SSECFilter:
    out: SSECFilter = {}  # type: ignore[typeddict-item]
    return out
