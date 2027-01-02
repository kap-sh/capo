"""Generated from Smithy shape ``com.amazonaws.batch#FrontOfQuotaSharesJobSummaryMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.front_of_quota_share_job_summary_list
    import capo_batch.types.string

FrontOfQuotaSharesJobSummaryMap: TypeAlias = dict[
    "capo_batch.types.string.String",
    "capo_batch.types.front_of_quota_share_job_summary_list.FrontOfQuotaShareJobSummaryList",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FrontOfQuotaSharesJobSummaryMap:
    out: FrontOfQuotaSharesJobSummaryMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_batch.types.front_of_quota_share_job_summary_list

        out[key] = (
            capo_batch.types.front_of_quota_share_job_summary_list._deserialize_json(
                value
            )
        )
    return out
