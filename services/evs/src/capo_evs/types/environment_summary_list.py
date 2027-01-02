"""Generated from Smithy shape ``com.amazonaws.evs#EnvironmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.environment_summary

EnvironmentSummaryList: TypeAlias = list[
    "capo_evs.types.environment_summary.EnvironmentSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EnvironmentSummaryList:
    import capo_evs.types.environment_summary

    out: EnvironmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.environment_summary._deserialize_aws_json_1_0(item))
    return out
