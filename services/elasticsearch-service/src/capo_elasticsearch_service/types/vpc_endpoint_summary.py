"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#VpcEndpointSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.domain_arn
    import capo_elasticsearch_service.types.string
    import capo_elasticsearch_service.types.vpc_endpoint_id
    import capo_elasticsearch_service.types.vpc_endpoint_status


class VpcEndpointSummary(TypedDict, closed=True):
    vpc_endpoint_id: NotRequired[
        "capo_elasticsearch_service.types.vpc_endpoint_id.VpcEndpointId"
    ]
    """<p>The unique identifier of the endpoint.</p>"""
    vpc_endpoint_owner: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>The creator of the endpoint.</p>"""
    domain_arn: NotRequired["capo_elasticsearch_service.types.domain_arn.DomainArn"]
    """<p>The Amazon Resource Name (ARN) of the domain associated with the endpoint.</p>"""
    status: NotRequired[
        "capo_elasticsearch_service.types.vpc_endpoint_status.VpcEndpointStatus"
    ]
    """<p>The current status of the endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcEndpointSummary:
    out: VpcEndpointSummary = {}  # type: ignore[typeddict-item]
    if data.get("VpcEndpointId") is not None:
        out["vpc_endpoint_id"] = data["VpcEndpointId"]
    if data.get("VpcEndpointOwner") is not None:
        out["vpc_endpoint_owner"] = data["VpcEndpointOwner"]
    if data.get("DomainArn") is not None:
        out["domain_arn"] = data["DomainArn"]
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.vpc_endpoint_status

        out["status"] = (
            capo_elasticsearch_service.types.vpc_endpoint_status._deserialize_json(
                data["Status"]
            )
        )
    return out
