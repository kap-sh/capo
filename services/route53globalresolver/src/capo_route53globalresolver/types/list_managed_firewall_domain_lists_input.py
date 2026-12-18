"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#ListManagedFirewallDomainListsInput``."""

from typing_extensions import NotRequired, TypedDict


class ListManagedFirewallDomainListsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to retrieve in a single call.</p>"""
    next_token: NotRequired["str"]
    """<p>A pagination token used for large sets of results that can't be returned in a single response.</p>"""
    managed_firewall_domain_list_type: "str"
    """<p>The category of the Manage DNS list either <code>THREAT</code> or <code>CONTENT</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListManagedFirewallDomainListsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListManagedFirewallDomainListsInput:
    out: ListManagedFirewallDomainListsInput = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("managedFirewallDomainListType") is not None:
        out["managed_firewall_domain_list_type"] = data["managedFirewallDomainListType"]
    else:
        out["managed_firewall_domain_list_type"] = ""
    return out
