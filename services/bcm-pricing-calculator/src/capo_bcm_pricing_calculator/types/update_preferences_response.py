"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#UpdatePreferencesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.rate_types


class UpdatePreferencesResponse(TypedDict, closed=True):
    management_account_rate_type_selections: NotRequired[
        "capo_bcm_pricing_calculator.types.rate_types.RateTypes"
    ]
    """<p> The updated preferred rate types for the management account. </p>"""
    member_account_rate_type_selections: NotRequired[
        "capo_bcm_pricing_calculator.types.rate_types.RateTypes"
    ]
    """<p> The updated preferred rate types for member accounts. </p>"""
    standalone_account_rate_type_selections: NotRequired[
        "capo_bcm_pricing_calculator.types.rate_types.RateTypes"
    ]
    """<p> The updated preferred rate types for a standalone account. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdatePreferencesResponse:
    out: UpdatePreferencesResponse = {}  # type: ignore[typeddict-item]
    if data.get("managementAccountRateTypeSelections") is not None:
        import capo_bcm_pricing_calculator.types.rate_types

        out["management_account_rate_type_selections"] = (
            capo_bcm_pricing_calculator.types.rate_types._deserialize_aws_json_1_0(
                data["managementAccountRateTypeSelections"]
            )
        )
    if data.get("memberAccountRateTypeSelections") is not None:
        import capo_bcm_pricing_calculator.types.rate_types

        out["member_account_rate_type_selections"] = (
            capo_bcm_pricing_calculator.types.rate_types._deserialize_aws_json_1_0(
                data["memberAccountRateTypeSelections"]
            )
        )
    if data.get("standaloneAccountRateTypeSelections") is not None:
        import capo_bcm_pricing_calculator.types.rate_types

        out["standalone_account_rate_type_selections"] = (
            capo_bcm_pricing_calculator.types.rate_types._deserialize_aws_json_1_0(
                data["standaloneAccountRateTypeSelections"]
            )
        )
    return out
