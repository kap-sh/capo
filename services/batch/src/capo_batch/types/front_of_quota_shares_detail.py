"""Generated from Smithy shape ``com.amazonaws.batch#FrontOfQuotaSharesDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.front_of_quota_shares_job_summary_map
    import capo_batch.types.long


class FrontOfQuotaSharesDetail(TypedDict, closed=True):
    quota_shares: NotRequired[
        "capo_batch.types.front_of_quota_shares_job_summary_map.FrontOfQuotaSharesJobSummaryMap"
    ]
    """<p>Contains a list of the first <code>RUNNABLE</code> job in each named quota share.</p>"""
    last_updated_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the first <code>RUNNABLE</code> job per quota share were all last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FrontOfQuotaSharesDetail:
    out: FrontOfQuotaSharesDetail = {}  # type: ignore[typeddict-item]
    if data.get("quotaShares") is not None:
        import capo_batch.types.front_of_quota_shares_job_summary_map

        out["quota_shares"] = (
            capo_batch.types.front_of_quota_shares_job_summary_map._deserialize_json(
                data["quotaShares"]
            )
        )
    if data.get("lastUpdatedAt") is not None:
        out["last_updated_at"] = data["lastUpdatedAt"]
    return out
