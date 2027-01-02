"""Generated from Smithy shape ``com.amazonaws.datazone#VpcPropertiesPatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.security_group_id
    import capo_datazone.types.vpc_connection_subnet_id_list
    import capo_datazone.types.vpc_id


class VpcPropertiesPatch(TypedDict, closed=True):
    vpc_id: NotRequired["capo_datazone.types.vpc_id.VpcId"]
    """<p>The identifier of the VPC.</p>"""
    subnet_ids: NotRequired[
        "capo_datazone.types.vpc_connection_subnet_id_list.VpcConnectionSubnetIdList"
    ]
    """<p>The subnet IDs of the VPC connection.</p>"""
    security_group_id: NotRequired[
        "capo_datazone.types.security_group_id.SecurityGroupId"
    ]
    """<p>The security group ID of the VPC connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VpcPropertiesPatch) -> dict:
    out: dict = {}
    if "vpc_id" in value:
        out["vpcId"] = value["vpc_id"]
    if "subnet_ids" in value:
        import capo_datazone.types.vpc_connection_subnet_id_list

        out["subnetIds"] = (
            capo_datazone.types.vpc_connection_subnet_id_list._serialize_json(
                value["subnet_ids"]
            )
        )
    if "security_group_id" in value:
        out["securityGroupId"] = value["security_group_id"]
    return out
