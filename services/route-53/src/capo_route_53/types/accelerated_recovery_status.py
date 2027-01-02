"""Generated from Smithy shape ``com.amazonaws.route53#AcceleratedRecoveryStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

AcceleratedRecoveryStatus: TypeAlias = Literal[
    "ENABLING",
    "ENABLE_FAILED",
    "ENABLING_HOSTED_ZONE_LOCKED",
    "ENABLED",
    "DISABLING",
    "DISABLE_FAILED",
    "DISABLED",
    "DISABLING_HOSTED_ZONE_LOCKED",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> AcceleratedRecoveryStatus:
    return cast(AcceleratedRecoveryStatus, text)


def _deserialize_xml(el: Element) -> AcceleratedRecoveryStatus:
    return _from_xml_text(el.text or "")
