"""Generated from Smithy shape ``com.amazonaws.batch#ArrayPropertiesSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.array_job_status_summary
    import capo_batch.types.integer
    import capo_batch.types.long


class ArrayPropertiesSummary(TypedDict, closed=True):
    size: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The size of the array job. This parameter is returned for parent array jobs.</p>"""
    index: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The job index within the array that's associated with this job. This parameter is returned for children of array jobs.</p>"""
    status_summary: NotRequired[
        "capo_batch.types.array_job_status_summary.ArrayJobStatusSummary"
    ]
    """<p>A summary of the number of array job children in each available job status. This parameter is returned for parent array jobs.</p>"""
    status_summary_last_updated_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the <code>statusSummary</code> was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ArrayPropertiesSummary:
    out: ArrayPropertiesSummary = {}  # type: ignore[typeddict-item]
    if data.get("size") is not None:
        out["size"] = data["size"]
    if data.get("index") is not None:
        out["index"] = data["index"]
    if data.get("statusSummary") is not None:
        import capo_batch.types.array_job_status_summary

        out["status_summary"] = (
            capo_batch.types.array_job_status_summary._deserialize_json(
                data["statusSummary"]
            )
        )
    if data.get("statusSummaryLastUpdatedAt") is not None:
        out["status_summary_last_updated_at"] = data["statusSummaryLastUpdatedAt"]
    return out
