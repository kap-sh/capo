"""Generated from Smithy shape ``com.amazonaws.batch#ServiceJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.service_job_summary

ServiceJobSummaryList: TypeAlias = list[
    "capo_batch.types.service_job_summary.ServiceJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceJobSummaryList:
    import capo_batch.types.service_job_summary

    out: ServiceJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.service_job_summary._deserialize_json(item))
    return out
