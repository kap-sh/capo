"""Generated from Smithy shape ``com.amazonaws.elbproxy#SecurityGroupDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elb_proxy.types.security_group_id


class SecurityGroupDetails(TypedDict, closed=True):
    security_group_id: "capo_elb_proxy.types.security_group_id.SecurityGroupId"
    """The ID of the security group."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SecurityGroupDetails) -> dict:
    out: dict = {}
    out["securityGroupId"] = value["security_group_id"]
    return out


def _deserialize_cbor(data: dict) -> SecurityGroupDetails:
    out: SecurityGroupDetails = {}  # type: ignore[typeddict-item]
    if data.get("securityGroupId") is not None:
        out["security_group_id"] = data["securityGroupId"]
    else:
        out["security_group_id"] = ""
    return out
