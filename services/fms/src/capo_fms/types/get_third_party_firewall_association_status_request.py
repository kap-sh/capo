"""Generated from Smithy shape ``com.amazonaws.fms#GetThirdPartyFirewallAssociationStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fms.types.third_party_firewall


class GetThirdPartyFirewallAssociationStatusRequest(TypedDict, closed=True):
    third_party_firewall: "capo_fms.types.third_party_firewall.ThirdPartyFirewall"
    """<p>The name of the third-party firewall vendor.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: GetThirdPartyFirewallAssociationStatusRequest,
) -> dict:
    out: dict = {}
    import capo_fms.types.third_party_firewall

    out["ThirdPartyFirewall"] = (
        capo_fms.types.third_party_firewall._serialize_aws_json_1_1(
            value["third_party_firewall"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetThirdPartyFirewallAssociationStatusRequest) -> dict:
    out: dict = {}
    import capo_fms.types.third_party_firewall

    out["ThirdPartyFirewall"] = capo_fms.types.third_party_firewall._serialize_cbor(
        value["third_party_firewall"]
    )
    return out
