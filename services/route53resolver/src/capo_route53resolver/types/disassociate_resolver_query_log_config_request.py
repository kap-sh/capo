"""Generated from Smithy shape ``com.amazonaws.route53resolver#DisassociateResolverQueryLogConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resource_id


class DisassociateResolverQueryLogConfigRequest(TypedDict, closed=True):
    resolver_query_log_config_id: "capo_route53resolver.types.resource_id.ResourceId"
    """<p>The ID of the query logging configuration that you want to disassociate a specified VPC from.</p>"""
    resource_id: "capo_route53resolver.types.resource_id.ResourceId"
    """<p>The ID of the Amazon VPC that you want to disassociate from a specified query logging configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateResolverQueryLogConfigRequest) -> dict:
    out: dict = {}
    out["ResolverQueryLogConfigId"] = value["resolver_query_log_config_id"]
    out["ResourceId"] = value["resource_id"]
    return out
