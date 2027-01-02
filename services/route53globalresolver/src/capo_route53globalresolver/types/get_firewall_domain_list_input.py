"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#GetFirewallDomainListInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.resource_id


class GetFirewallDomainListInput(TypedDict, closed=True):
    firewall_domain_list_id: "capo_route53globalresolver.types.resource_id.ResourceId"
    """<p>ID of the domain list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetFirewallDomainListInput) -> dict:
    out: dict = {}
    return out
