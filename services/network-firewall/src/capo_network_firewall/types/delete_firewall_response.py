"""Generated from Smithy shape ``com.amazonaws.networkfirewall#DeleteFirewallResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.firewall
    import capo_network_firewall.types.firewall_status


class DeleteFirewallResponse(TypedDict, closed=True):
    firewall: NotRequired["capo_network_firewall.types.firewall.Firewall"]
    firewall_status: NotRequired[
        "capo_network_firewall.types.firewall_status.FirewallStatus"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteFirewallResponse:
    out: DeleteFirewallResponse = {}  # type: ignore[typeddict-item]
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
def _deserialize_cbor(data: dict) -> DeleteFirewallResponse:
    out: DeleteFirewallResponse = {}  # type: ignore[typeddict-item]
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
