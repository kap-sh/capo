"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#InvoicingEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.bounded_string


class InvoicingEntity(TypedDict, closed=True):
    legal_name: NotRequired[
        "capo_marketplace_agreement.types.bounded_string.BoundedString"
    ]
    """<p>Legal name of the entity issuing the invoice.</p>"""
    branch_name: NotRequired[
        "capo_marketplace_agreement.types.bounded_string.BoundedString"
    ]
    """<p>The branch where the issuing entity is operating from.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InvoicingEntity:
    out: InvoicingEntity = {}  # type: ignore[typeddict-item]
    if data.get("legalName") is not None:
        out["legal_name"] = data["legalName"]
    if data.get("branchName") is not None:
        out["branch_name"] = data["branchName"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> InvoicingEntity:
    out: InvoicingEntity = {}  # type: ignore[typeddict-item]
    if data.get("legalName") is not None:
        out["legal_name"] = data["legalName"]
    if data.get("branchName") is not None:
        out["branch_name"] = data["branchName"]
    return out
