"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BuyerAgreementApprovalPolicyRule``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule_name


class BuyerAgreementApprovalPolicyRule(TypedDict, closed=True):
    name: "capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule_name.BuyerAgreementApprovalPolicyRuleName"
    """<p>The name of the approval rule, as defined in the approval policy.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BuyerAgreementApprovalPolicyRule) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out


def deserialize_aws_json_1_0(data: dict) -> BuyerAgreementApprovalPolicyRule:
    out: BuyerAgreementApprovalPolicyRule = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BuyerAgreementApprovalPolicyRule) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out


def deserialize_cbor(data: dict) -> BuyerAgreementApprovalPolicyRule:
    out: BuyerAgreementApprovalPolicyRule = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    return out
