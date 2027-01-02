"""Generated from Smithy shape ``com.amazonaws.iot#JobExecutionSummaryForThingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.job_execution_summary_for_thing

JobExecutionSummaryForThingList: TypeAlias = list[
    "capo_iot.types.job_execution_summary_for_thing.JobExecutionSummaryForThing"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobExecutionSummaryForThingList:
    import capo_iot.types.job_execution_summary_for_thing

    out: JobExecutionSummaryForThingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.job_execution_summary_for_thing._deserialize_json(item)
        )
    return out
