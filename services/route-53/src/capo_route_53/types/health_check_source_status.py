"""Generated from Smithy shape ``com.amazonaws.route53#HealthCheckSourceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_route_53._protocol.xml import Element

HealthCheckSourceStatus: TypeAlias = Literal[
    "CREATE_PENDING",
    "CREATE_IN_PROGRESS",
    "CREATE_COMPLETED",
    "CREATE_FAILED",
    "DELETE_PENDING",
    "DELETE_IN_PROGRESS",
    "DELETE_COMPLETED",
    "DELETE_FAILED",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> HealthCheckSourceStatus:
    return cast(HealthCheckSourceStatus, text)


def _deserialize_xml(el: Element) -> HealthCheckSourceStatus:
    return _from_xml_text(el.text or "")
