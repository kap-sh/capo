"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#UpdateVpcEndpointDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.security_group_ids
    import capo_opensearchserverless.types.subnet_ids
    import capo_opensearchserverless.types.vpc_endpoint_id
    import capo_opensearchserverless.types.vpc_endpoint_name
    import capo_opensearchserverless.types.vpc_endpoint_status


class UpdateVpcEndpointDetail(TypedDict, closed=True):
    id: NotRequired["capo_opensearchserverless.types.vpc_endpoint_id.VpcEndpointId"]
    """<p>The unique identifier of the endpoint.</p>"""
    name: NotRequired[
        "capo_opensearchserverless.types.vpc_endpoint_name.VpcEndpointName"
    ]
    """<p>The name of the endpoint.</p>"""
    status: NotRequired[
        "capo_opensearchserverless.types.vpc_endpoint_status.VpcEndpointStatus"
    ]
    """<p>The current status of the endpoint update process.</p>"""
    subnet_ids: NotRequired["capo_opensearchserverless.types.subnet_ids.SubnetIds"]
    """<p>The ID of the subnets from which you access OpenSearch Serverless.</p>"""
    security_group_ids: NotRequired[
        "capo_opensearchserverless.types.security_group_ids.SecurityGroupIds"
    ]
    """<p>The unique identifiers of the security groups that define the ports, protocols, and sources for inbound traffic that you are authorizing into your endpoint.</p>"""
    last_modified_date: NotRequired["int"]
    """<p>The timestamp of when the endpoint was last modified.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateVpcEndpointDetail:
    out: UpdateVpcEndpointDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("subnetIds") is not None:
        import capo_opensearchserverless.types.subnet_ids

        out["subnet_ids"] = (
            capo_opensearchserverless.types.subnet_ids._deserialize_aws_json_1_0(
                data["subnetIds"]
            )
        )
    if data.get("securityGroupIds") is not None:
        import capo_opensearchserverless.types.security_group_ids

        out["security_group_ids"] = (
            capo_opensearchserverless.types.security_group_ids._deserialize_aws_json_1_0(
                data["securityGroupIds"]
            )
        )
    if data.get("lastModifiedDate") is not None:
        out["last_modified_date"] = data["lastModifiedDate"]
    return out
