"""Generated from Smithy shape ``com.amazonaws.s3#EventBridgeConfiguration``."""

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement


class EventBridgeConfiguration(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _serialize_xml(value: EventBridgeConfiguration, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def _deserialize_xml(el: Element) -> EventBridgeConfiguration:
    out: EventBridgeConfiguration = {}  # type: ignore[typeddict-item]
    return out
