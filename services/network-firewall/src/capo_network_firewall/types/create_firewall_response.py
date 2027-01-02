"""Generated from Smithy shape ``com.amazonaws.networkfirewall#CreateFirewallResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.firewall
    import capo_network_firewall.types.firewall_status


class CreateFirewallResponse(TypedDict, closed=True):
    firewall: NotRequired["capo_network_firewall.types.firewall.Firewall"]
    """<p>The configuration settings for the firewall. These settings include the firewall policy and the subnets in your VPC to use for the firewall endpoints. </p>"""
    firewall_status: NotRequired[
        "capo_network_firewall.types.firewall_status.FirewallStatus"
    ]
    """<p>Detailed information about the current status of a <a>Firewall</a>. You can retrieve this for a firewall by calling <a>DescribeFirewall</a> and providing the firewall name and ARN.</p> <p>The firewall status indicates a combined status. It indicates whether all subnets are up-to-date with the latest firewall configurations, which is based on the sync states config values, and also whether all subnets have their endpoints fully enabled, based on their sync states attachment values. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateFirewallResponse:
    out: CreateFirewallResponse = {}  # type: ignore[typeddict-item]
    if data.get("Firewall") is not None:
        import capo_network_firewall.types.firewall

        out["firewall"] = (
            capo_network_firewall.types.firewall._deserialize_aws_json_1_0(
                data["Firewall"]
            )
        )
    if data.get("FirewallStatus") is not None:
        import capo_network_firewall.types.firewall_status

        out["firewall_status"] = (
            capo_network_firewall.types.firewall_status._deserialize_aws_json_1_0(
                data["FirewallStatus"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateFirewallResponse:
    out: CreateFirewallResponse = {}  # type: ignore[typeddict-item]
    if data.get("Firewall") is not None:
        import capo_network_firewall.types.firewall

        out["firewall"] = capo_network_firewall.types.firewall._deserialize_cbor(
            data["Firewall"]
        )
    if data.get("FirewallStatus") is not None:
        import capo_network_firewall.types.firewall_status

        out["firewall_status"] = (
            capo_network_firewall.types.firewall_status._deserialize_cbor(
                data["FirewallStatus"]
            )
        )
    return out
