"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsDmsReplicationInstanceVpcSecurityGroupsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsDmsReplicationInstanceVpcSecurityGroupsDetails(TypedDict, closed=True):
    vpc_security_group_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The identifier of the VPC security group that’s associated with the replication instance. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsDmsReplicationInstanceVpcSecurityGroupsDetails) -> dict:
    out: dict = {}
    if "vpc_security_group_id" in value:
        out["VpcSecurityGroupId"] = value["vpc_security_group_id"]
    return out


def _deserialize_json(data: dict) -> AwsDmsReplicationInstanceVpcSecurityGroupsDetails:
    out: AwsDmsReplicationInstanceVpcSecurityGroupsDetails = {}  # type: ignore[typeddict-item]
    if data.get("VpcSecurityGroupId") is not None:
        out["vpc_security_group_id"] = data["VpcSecurityGroupId"]
    return out
