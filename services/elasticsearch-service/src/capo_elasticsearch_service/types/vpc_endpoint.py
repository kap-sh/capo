"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#VpcEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.aws_account
    import capo_elasticsearch_service.types.domain_arn
    import capo_elasticsearch_service.types.endpoint
    import capo_elasticsearch_service.types.vpc_derived_info
    import capo_elasticsearch_service.types.vpc_endpoint_id
    import capo_elasticsearch_service.types.vpc_endpoint_status


class VpcEndpoint(TypedDict, closed=True):
    vpc_endpoint_id: NotRequired[
        "capo_elasticsearch_service.types.vpc_endpoint_id.VpcEndpointId"
    ]
    """<p>The unique identifier of the endpoint.</p>"""
    vpc_endpoint_owner: NotRequired[
        "capo_elasticsearch_service.types.aws_account.AWSAccount"
    ]
    """<p>The creator of the endpoint.</p>"""
    domain_arn: NotRequired["capo_elasticsearch_service.types.domain_arn.DomainArn"]
    """<p>The Amazon Resource Name (ARN) of the domain associated with the endpoint.</p>"""
    vpc_options: NotRequired[
        "capo_elasticsearch_service.types.vpc_derived_info.VPCDerivedInfo"
    ]
    """<p>Options to specify the subnets and security groups for an Amazon OpenSearch Service VPC endpoint.</p>"""
    status: NotRequired[
        "capo_elasticsearch_service.types.vpc_endpoint_status.VpcEndpointStatus"
    ]
    """<p>The current status of the endpoint.</p>"""
    endpoint: NotRequired["capo_elasticsearch_service.types.endpoint.Endpoint"]
    """<p>The connection endpoint ID for connecting to the domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcEndpoint:
    out: VpcEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("VpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["VpcEndpointId"]
    if data.get("VpcEndpointOwner") is not None:
        out["vpc_endpoint_owner"] = data["VpcEndpointOwner"]
    if data.get("DomainArn") is not None:
        out["domain_arn"] = data["DomainArn"]
    if data.get("VpcOptions") is not None:
        import capo_elasticsearch_service.types.vpc_derived_info

        out["vpc_options"] = (
            capo_elasticsearch_service.types.vpc_derived_info._deserialize_json(
                data["VpcOptions"]
            )
        )
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.vpc_endpoint_status

        out["status"] = (
            capo_elasticsearch_service.types.vpc_endpoint_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    return out
