"""Generated from Smithy shape ``com.amazonaws.route53resolver#AutoAllowlistConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.initial_data_timeframe_hours
    import capo_route53resolver.types.resource_id


class AutoAllowlistConfig(TypedDict, closed=True):
    initial_data_timeframe_hours: "capo_route53resolver.types.initial_data_timeframe_hours.InitialDataTimeframeHours"
    """<p>The look-back window, in hours, of historical DNS traffic that DNS Firewall uses to seed the initial set of observed domains when you create the rule. Valid values are from <code>1</code> to <code>168</code> (7 days). You can't change this value after you create the rule.</p>"""
    import_from_firewall_domain_list_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>The ID of a domain list whose domains DNS Firewall copies into the AutoAllowlist rule's managed domain list after you create the rule. You must own the source list, and it must be in <code>COMPLETE</code> status, in the same Region, and not a managed or AutoAllowlist list. DNS Firewall reads the source list while the copy runs, so don't change or delete it until the managed list's status is no longer <code>IMPORTING</code>. A change made to the source list during the copy can be reflected in the managed list, and deleting the source list fails the copy. The managed list then has status <code>COMPLETE</code>, or <code>COMPLETE_IMPORT_FAILED</code> if the copy failed. DNS Firewall uses this value only when you create the rule.</p>"""
    auto_allowlist_firewall_domain_list_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>The ID of the managed domain list that DNS Firewall creates and maintains for this AutoAllowlist rule. The list is named <code>AutoAllowlist - </code> followed by the rule name, cut to 64 characters, and is renamed when you rename the rule. DNS Firewall returns this value in responses. You can't set it.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AutoAllowlistConfig) -> dict:
    out: dict = {}
    out["InitialDataTimeframeHours"] = value["initial_data_timeframe_hours"]
    if "import_from_firewall_domain_list_id" in value:
        out["ImportFromFirewallDomainListId"] = value[
            "import_from_firewall_domain_list_id"
        ]
    if "auto_allowlist_firewall_domain_list_id" in value:
        out["AutoAllowlistFirewallDomainListId"] = value[
            "auto_allowlist_firewall_domain_list_id"
        ]
    return out


def _deserialize_aws_json_1_1(data: dict) -> AutoAllowlistConfig:
    out: AutoAllowlistConfig = {}  # type: ignore[typeddict-item]
    if data.get("InitialDataTimeframeHours") is not None:
        out["initial_data_timeframe_hours"] = data["InitialDataTimeframeHours"]
    else:
        out["initial_data_timeframe_hours"] = 0
    if data.get("ImportFromFirewallDomainListId") is not None:
        out["import_from_firewall_domain_list_id"] = data[
            "ImportFromFirewallDomainListId"
        ]
    if data.get("AutoAllowlistFirewallDomainListId") is not None:
        out["auto_allowlist_firewall_domain_list_id"] = data[
            "AutoAllowlistFirewallDomainListId"
        ]
    return out
