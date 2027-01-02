"""Generated from Smithy shape ``com.amazonaws.batch#GetJobQueueSnapshotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.front_of_queue_detail
    import capo_batch.types.front_of_quota_shares_detail
    import capo_batch.types.queue_snapshot_utilization_detail


class GetJobQueueSnapshotResponse(TypedDict, closed=True):
    front_of_queue: NotRequired[
        "capo_batch.types.front_of_queue_detail.FrontOfQueueDetail"
    ]
    """<p>The list of the first 100 <code>RUNNABLE</code> jobs in each job queue. For first-in-first-out (FIFO) job queues, jobs are ordered based on their submission time. For job queues with an attached fair-share scheduling (FSS) or quota-share policy, jobs are ordered based on their job priority and share usage.</p>"""
    front_of_quota_shares: NotRequired[
        "capo_batch.types.front_of_quota_shares_detail.FrontOfQuotaSharesDetail"
    ]
    """<p>The first <code>RUNNABLE</code> job in each quota share. Jobs are ordered based on their job priority and share usage.</p>"""
    queue_utilization: NotRequired[
        "capo_batch.types.queue_snapshot_utilization_detail.QueueSnapshotUtilizationDetail"
    ]
    """<p>The job queue's capacity utilization, including total usage and breakdown per given share.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetJobQueueSnapshotResponse:
    out: GetJobQueueSnapshotResponse = {}  # type: ignore[typeddict-item]
    if data.get("frontOfQueue") is not None:
        import capo_batch.types.front_of_queue_detail

        out["front_of_queue"] = (
            capo_batch.types.front_of_queue_detail._deserialize_json(
                data["frontOfQueue"]
            )
        )
    if data.get("frontOfQuotaShares") is not None:
        import capo_batch.types.front_of_quota_shares_detail

        out["front_of_quota_shares"] = (
            capo_batch.types.front_of_quota_shares_detail._deserialize_json(
                data["frontOfQuotaShares"]
            )
        )
    if data.get("queueUtilization") is not None:
        import capo_batch.types.queue_snapshot_utilization_detail

        out["queue_utilization"] = (
            capo_batch.types.queue_snapshot_utilization_detail._deserialize_json(
                data["queueUtilization"]
            )
        )
    return out
