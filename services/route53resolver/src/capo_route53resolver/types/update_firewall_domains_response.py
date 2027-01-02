"""Generated from Smithy shape ``com.amazonaws.route53resolver#UpdateFirewallDomainsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_domain_list_status
    import capo_route53resolver.types.name
    import capo_route53resolver.types.resource_id
    import capo_route53resolver.types.status_message


class UpdateFirewallDomainsResponse(TypedDict, closed=True):
    id: NotRequired["capo_route53resolver.types.resource_id.ResourceId"]
    """<p>The ID of the firewall domain list that DNS Firewall just updated.</p>"""
    name: NotRequired["capo_route53resolver.types.name.Name"]
    """<p>The name of the domain list. </p>"""
    status: NotRequired[
        "capo_route53resolver.types.firewall_domain_list_status.FirewallDomainListStatus"
    ]
    """<p>Status of the <code>UpdateFirewallDomains</code> request.</p>"""
    status_message: NotRequired[
        "capo_route53resolver.types.status_message.StatusMessage"
    ]
    """<p>Additional information about the status of the list, if available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateFirewallDomainsResponse:
    out: UpdateFirewallDomainsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_route53resolver.types.firewall_domain_list_status

        out["status"] = (
            capo_route53resolver.types.firewall_domain_list_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
