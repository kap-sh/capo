"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#UpdatePreferencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.rate_types


class UpdatePreferencesRequest(TypedDict, closed=True):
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
def _serialize_aws_json_1_0(value: UpdatePreferencesRequest) -> dict:
    out: dict = {}
    if "management_account_rate_type_selections" in value:
        import capo_bcm_pricing_calculator.types.rate_types

        out["managementAccountRateTypeSelections"] = (
            capo_bcm_pricing_calculator.types.rate_types._serialize_aws_json_1_0(
                value["management_account_rate_type_selections"]
            )
        )
    if "member_account_rate_type_selections" in value:
        import capo_bcm_pricing_calculator.types.rate_types

        out["memberAccountRateTypeSelections"] = (
            capo_bcm_pricing_calculator.types.rate_types._serialize_aws_json_1_0(
                value["member_account_rate_type_selections"]
            )
        )
    if "standalone_account_rate_type_selections" in value:
        import capo_bcm_pricing_calculator.types.rate_types

        out["standaloneAccountRateTypeSelections"] = (
            capo_bcm_pricing_calculator.types.rate_types._serialize_aws_json_1_0(
                value["standalone_account_rate_type_selections"]
            )
        )
    return out
