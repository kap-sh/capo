"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#CreateVpcEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.client_token
    import capo_elasticsearch_service.types.domain_arn
    import capo_elasticsearch_service.types.vpc_options


class CreateVpcEndpointRequest(TypedDict, closed=True):
    domain_arn: "capo_elasticsearch_service.types.domain_arn.DomainArn"
    """<p>The Amazon Resource Name (ARN) of the domain to grant access to.</p>"""
    vpc_options: "capo_elasticsearch_service.types.vpc_options.VPCOptions"
    """<p>Options to specify the subnets and security groups for the endpoint.</p>"""
    client_token: NotRequired[
        "capo_elasticsearch_service.types.client_token.ClientToken"
    ]
    """<p>Unique, case-sensitive identifier to ensure idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateVpcEndpointRequest) -> dict:
    out: dict = {}
    out["DomainArn"] = value["domain_arn"]
    import capo_elasticsearch_service.types.vpc_options

    out["VpcOptions"] = capo_elasticsearch_service.types.vpc_options._serialize_json(
        value["vpc_options"]
    )
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out
