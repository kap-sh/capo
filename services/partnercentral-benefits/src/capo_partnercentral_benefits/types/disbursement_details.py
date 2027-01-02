"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#DisbursementDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.issuance_detail
    import capo_partnercentral_benefits.types.monetary_value


class DisbursementDetails(TypedDict, closed=True):
    disbursed_amount: NotRequired[
        "capo_partnercentral_benefits.types.monetary_value.MonetaryValue"
    ]
    """<p>The total amount that has been disbursed for this benefit allocation.</p>"""
    issuance_details: NotRequired[
        "capo_partnercentral_benefits.types.issuance_detail.IssuanceDetail"
    ]
    """<p>Detailed information about how the disbursement was issued and processed.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DisbursementDetails:
    out: DisbursementDetails = {}  # type: ignore[typeddict-item]
    if data.get("DisbursedAmount") is not None:
        import capo_partnercentral_benefits.types.monetary_value

        out["disbursed_amount"] = (
            capo_partnercentral_benefits.types.monetary_value._deserialize_aws_json_1_0(
                data["DisbursedAmount"]
            )
        )
    if data.get("IssuanceDetails") is not None:
        import capo_partnercentral_benefits.types.issuance_detail

        out["issuance_details"] = (
            capo_partnercentral_benefits.types.issuance_detail._deserialize_aws_json_1_0(
                data["IssuanceDetails"]
            )
        )
    return out
