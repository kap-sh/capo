"""Generated from Smithy shape ``com.amazonaws.ssmincidents#ResponsePlanSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.response_plan_summary

ResponsePlanSummaryList: TypeAlias = list[
    "capo_ssm_incidents.types.response_plan_summary.ResponsePlanSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResponsePlanSummaryList:
    import capo_ssm_incidents.types.response_plan_summary

    out: ResponsePlanSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_incidents.types.response_plan_summary._deserialize_json(item)
        )
    return out
