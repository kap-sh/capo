"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetFirewallConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resource_id


class GetFirewallConfigRequest(TypedDict, closed=True):
    resource_id: "capo_route53resolver.types.resource_id.ResourceId"
    """<p>The ID of the VPC from Amazon VPC that the configuration is for.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetFirewallConfigRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    return out
