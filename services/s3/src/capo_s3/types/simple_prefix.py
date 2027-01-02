"""Generated from Smithy shape ``com.amazonaws.s3#SimplePrefix``."""

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement


class SimplePrefix(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(value: SimplePrefix, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def _deserialize_xml(el: Element) -> SimplePrefix:
    out: SimplePrefix = {}  # type: ignore[typeddict-item]
    return out
