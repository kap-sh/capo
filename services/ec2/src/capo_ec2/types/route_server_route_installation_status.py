"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerRouteInstallationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerRouteInstallationStatus: TypeAlias = Literal[
    "installed",
    "rejected",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RouteServerRouteInstallationStatus:
    return cast(RouteServerRouteInstallationStatus, text)


def _deserialize_ec2_query(el: Element) -> RouteServerRouteInstallationStatus:
    return _from_ec2_query_text(el.text or "")
