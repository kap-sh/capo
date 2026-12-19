"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#CommitmentTerm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.commitment_amount
    import capo_marketplace_agreement.types.currency_code
    import capo_marketplace_agreement.types.term_id
    import capo_marketplace_agreement.types.unversioned_term_type


class CommitmentTerm(TypedDict, closed=True):
    type: "capo_marketplace_agreement.types.unversioned_term_type.UnversionedTermType"
    """<p>Type of the term.</p>"""
    id: NotRequired["capo_marketplace_agreement.types.term_id.TermId"]
    """<p>The unique identifier for the term.</p>"""
    total_amount: NotRequired[
        "capo_marketplace_agreement.types.commitment_amount.CommitmentAmount"
    ]
    """<p>The total amount committed for the duration of the agreement, before tax, in the currency given by <code>currencyCode</code>.</p>"""
    currency_code: NotRequired[
        "capo_marketplace_agreement.types.currency_code.CurrencyCode"
    ]
    """<p>The currency of the committed pre-tax amount.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CommitmentTerm) -> dict:
    out: dict = {}
    out["type"] = value["type"]
    if "id" in value:
        out["id"] = value["id"]
    if "total_amount" in value:
        out["totalAmount"] = value["total_amount"]
    if "currency_code" in value:
        out["currencyCode"] = value["currency_code"]
    return out


def deserialize_aws_json_1_0(data: dict) -> CommitmentTerm:
    out: CommitmentTerm = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    else:
        out["type"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("totalAmount") is not None:
        out["total_amount"] = data["totalAmount"]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CommitmentTerm) -> dict:
    out: dict = {}
    out["type"] = value["type"]
    if "id" in value:
        out["id"] = value["id"]
    if "total_amount" in value:
        out["totalAmount"] = value["total_amount"]
    if "currency_code" in value:
        out["currencyCode"] = value["currency_code"]
    return out


def deserialize_cbor(data: dict) -> CommitmentTerm:
    out: CommitmentTerm = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    else:
        out["type"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("totalAmount") is not None:
        out["total_amount"] = data["totalAmount"]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    return out
