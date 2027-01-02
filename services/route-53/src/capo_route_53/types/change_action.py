"""Generated from Smithy shape ``com.amazonaws.route53#ChangeAction``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

ChangeAction: TypeAlias = Literal[
    "CREATE",
    "DELETE",
    "UPSERT",
]


# --- restXml ser/de ---
def _to_xml_text(value: ChangeAction) -> str:
    return value


def _from_xml_text(text: str) -> ChangeAction:
    return cast(ChangeAction, text)


def _serialize_xml(value: ChangeAction, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ChangeAction:
    return _from_xml_text(el.text or "")
