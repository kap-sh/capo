"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#UpdateVpcEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.vpc_endpoint_id
    import capo_elasticsearch_service.types.vpc_options


class UpdateVpcEndpointRequest(TypedDict, closed=True):
    vpc_endpoint_id: "capo_elasticsearch_service.types.vpc_endpoint_id.VpcEndpointId"
    """<p>Unique identifier of the VPC endpoint to be updated.</p>"""
    vpc_options: "capo_elasticsearch_service.types.vpc_options.VPCOptions"
    """<p>The security groups and/or subnets to add, remove, or modify.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateVpcEndpointRequest) -> dict:
    out: dict = {}
    out["VpcEndpointId"] = value["vpc_endpoint_id"]
    import capo_elasticsearch_service.types.vpc_options

    out["VpcOptions"] = capo_elasticsearch_service.types.vpc_options._serialize_json(
        value["vpc_options"]
    )
    return out
