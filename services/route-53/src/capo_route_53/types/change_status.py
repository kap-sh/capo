"""Generated from Smithy shape ``com.amazonaws.route53#ChangeStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

ChangeStatus: TypeAlias = Literal[
    "PENDING",
    "INSYNC",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> ChangeStatus:
    return cast(ChangeStatus, text)


def _deserialize_xml(el: Element) -> ChangeStatus:
    return _from_xml_text(el.text or "")
