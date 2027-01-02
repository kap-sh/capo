"""Generated from Smithy shape ``com.amazonaws.route53resolver#GetFirewallDomainListRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.resource_id


class GetFirewallDomainListRequest(TypedDict, closed=True):
    firewall_domain_list_id: "capo_route53resolver.types.resource_id.ResourceId"
    """<p>The ID of the domain list. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetFirewallDomainListRequest) -> dict:
    out: dict = {}
    out["FirewallDomainListId"] = value["firewall_domain_list_id"]
    return out
