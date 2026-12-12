"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanErrorDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_error_detail

BusinessPlanErrorDetailList: TypeAlias = list[
    "capo_partnercentral_account.types.business_plan_error_detail.BusinessPlanErrorDetail"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanErrorDetailList) -> list:
    import capo_partnercentral_account.types.business_plan_error_detail

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_account.types.business_plan_error_detail.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> BusinessPlanErrorDetailList:
    import capo_partnercentral_account.types.business_plan_error_detail

    out: BusinessPlanErrorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_account.types.business_plan_error_detail.deserialize_aws_json_1_0(
                item
            )
        )
    return out
