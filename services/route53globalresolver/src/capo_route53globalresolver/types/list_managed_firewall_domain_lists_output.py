"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#ListManagedFirewallDomainListsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.managed_firewall_domain_lists


class ListManagedFirewallDomainListsOutput(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A pagination token used for large sets of results that can't be returned in a single response. Provide this token in the next call to get the results not returned in this call.</p>"""
    managed_firewall_domain_lists: "capo_route53globalresolver.types.managed_firewall_domain_lists.ManagedFirewallDomainLists"
    """<p>List of the Managed Domain Lists.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListManagedFirewallDomainListsOutput:
    out: ListManagedFirewallDomainListsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("managedFirewallDomainLists") is not None:
        import capo_route53globalresolver.types.managed_firewall_domain_lists

        out["managed_firewall_domain_lists"] = (
            capo_route53globalresolver.types.managed_firewall_domain_lists._deserialize_json(
                data["managedFirewallDomainLists"]
            )
        )
    else:
        out["managed_firewall_domain_lists"] = []
    return out
