"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanErrorDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_error_detail

BusinessPlanErrorDetailList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_error_detail.BusinessPlanErrorDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BusinessPlanErrorDetailList:
    import capo_partnercentral_account.types.business_plan_error_detail

    out: BusinessPlanErrorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_error_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
