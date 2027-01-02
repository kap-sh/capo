"""Generated from Smithy shape ``com.amazonaws.route53#AccountLimitType``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element, SubElement

AccountLimitType: TypeAlias = Literal[
    "MAX_HEALTH_CHECKS_BY_OWNER",
    "MAX_HOSTED_ZONES_BY_OWNER",
    "MAX_TRAFFIC_POLICY_INSTANCES_BY_OWNER",
    "MAX_REUSABLE_DELEGATION_SETS_BY_OWNER",
    "MAX_TRAFFIC_POLICIES_BY_OWNER",
    "MAX_HEALTH_CHECK_SOURCES_BY_OWNER",
]


# --- restXml ser/de ---
def _to_xml_text(value: AccountLimitType) -> str:
    return value


def _from_xml_text(text: str) -> AccountLimitType:
    return cast(AccountLimitType, text)


def _serialize_xml(value: AccountLimitType, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> AccountLimitType:
    return _from_xml_text(el.text or "")
