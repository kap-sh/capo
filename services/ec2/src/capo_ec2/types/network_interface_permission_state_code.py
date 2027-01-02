"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfacePermissionStateCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NetworkInterfacePermissionStateCode: TypeAlias = Literal[
    "pending",
    "granted",
    "revoking",
    "revoked",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NetworkInterfacePermissionStateCode:
    return cast(NetworkInterfacePermissionStateCode, text)


def _deserialize_ec2_query(el: Element) -> NetworkInterfacePermissionStateCode:
    return _from_ec2_query_text(el.text or "")
