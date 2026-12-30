"""Generated from Smithy shape ``com.amazonaws.route53#ChangeHistoryOperation``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

ChangeHistoryOperation: TypeAlias = Literal[
    "CreateHostedZone",
    "DeleteHostedZone",
    "ChangeResourceRecordSets",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> ChangeHistoryOperation:
    return cast(ChangeHistoryOperation, text)


def deserialize_xml(el: Element) -> ChangeHistoryOperation:
    return from_xml_text(el.text or "")
