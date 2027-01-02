"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#DescribeAgreementInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.resource_id


class DescribeAgreementInput(TypedDict, closed=True):
    agreement_id: "capo_marketplace_agreement.types.resource_id.ResourceId"
    """<p>The unique identifier of the agreement.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeAgreementInput) -> dict:
    out: dict = {}
    out["agreementId"] = value["agreement_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeAgreementInput) -> dict:
    out: dict = {}
    out["agreementId"] = value["agreement_id"]
    return out
