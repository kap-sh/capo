"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#VPCDerivedInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.string
    import capo_elasticsearch_service.types.string_list


class VPCDerivedInfo(TypedDict, closed=True):
    vpc_id: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The VPC Id for the Elasticsearch domain. Exists only if the domain was created with VPCOptions.</p>"""
    subnet_ids: NotRequired["capo_elasticsearch_service.types.string_list.StringList"]
    """<p>Specifies the subnets for VPC endpoint.</p>"""
    availability_zones: NotRequired[
        "capo_elasticsearch_service.types.string_list.StringList"
    ]
    """<p>The availability zones for the Elasticsearch domain. Exists only if the domain was created with VPCOptions.</p>"""
    security_group_ids: NotRequired[
        "capo_elasticsearch_service.types.string_list.StringList"
    ]
    """<p>Specifies the security groups for VPC endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VPCDerivedInfo:
    out: VPCDerivedInfo = {}  # type: ignore[typeddict-item]
    if data.get("VPCId") is not None:
        out["vpc_id"] = data["VPCId"]
    if data.get("SubnetIds") is not None:
        import capo_elasticsearch_service.types.string_list

        out["subnet_ids"] = (
            capo_elasticsearch_service.types.string_list._deserialize_json(
                data["SubnetIds"]
            )
        )
    if data.get("AvailabilityZones") is not None:
        import capo_elasticsearch_service.types.string_list

        out["availability_zones"] = (
            capo_elasticsearch_service.types.string_list._deserialize_json(
                data["AvailabilityZones"]
            )
        )
    if data.get("SecurityGroupIds") is not None:
        import capo_elasticsearch_service.types.string_list

        out["security_group_ids"] = (
            capo_elasticsearch_service.types.string_list._deserialize_json(
                data["SecurityGroupIds"]
            )
        )
    return out
