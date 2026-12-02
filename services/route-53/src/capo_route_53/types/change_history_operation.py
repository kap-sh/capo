"""Generated from Smithy shape ``com.amazonaws.route53#ChangeHistoryOperation``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

ChangeHistoryOperation: TypeAlias = Literal[
    "CreateHostedZone",
    "DeleteHostedZone",
    "ChangeResourceRecordSets",
]


# --- restXml ser/de ---
def to_xml_text(value: ChangeHistoryOperation) -> str:
    return value


def from_xml_text(text: str) -> ChangeHistoryOperation:
    return cast(ChangeHistoryOperation, text)


def serialize_xml(value: ChangeHistoryOperation, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = to_xml_text(value)


def deserialize_xml(el: Element) -> ChangeHistoryOperation:
    return from_xml_text(el.text or "")
