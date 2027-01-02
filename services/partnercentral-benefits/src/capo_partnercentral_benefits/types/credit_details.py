"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#CreditDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_partnercentral_benefits.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.credit_codes
    import capo_partnercentral_benefits.types.monetary_value


class CreditDetails(TypedDict, closed=True):
    allocated_amount: "capo_partnercentral_benefits.types.monetary_value.MonetaryValue"
    """<p>The total amount of credits that have been allocated for this benefit.</p>"""
    issued_amount: "capo_partnercentral_benefits.types.monetary_value.MonetaryValue"
    """<p>The amount of credits that have actually been issued and are available for use.</p>"""
    codes: "capo_partnercentral_benefits.types.credit_codes.CreditCodes"
    """<p>A list of credit codes that have been generated for this benefit allocation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreditDetails:
    out: CreditDetails = {}  # type: ignore[typeddict-item]
    if data.get("AllocatedAmount") is not None:
        import capo_partnercentral_benefits.types.monetary_value

        out["allocated_amount"] = (
            capo_partnercentral_benefits.types.monetary_value._deserialize_aws_json_1_0(
                data["AllocatedAmount"]
            )
        )
    else:
        raise DeserializationError("CreditDetails.allocated_amount required")
    if data.get("IssuedAmount") is not None:
        import capo_partnercentral_benefits.types.monetary_value

        out["issued_amount"] = (
            capo_partnercentral_benefits.types.monetary_value._deserialize_aws_json_1_0(
                data["IssuedAmount"]
            )
        )
    else:
        raise DeserializationError("CreditDetails.issued_amount required")
    if data.get("Codes") is not None:
        import capo_partnercentral_benefits.types.credit_codes

        out["codes"] = (
            capo_partnercentral_benefits.types.credit_codes._deserialize_aws_json_1_0(
                data["Codes"]
            )
        )
    else:
        out["codes"] = []
    return out
