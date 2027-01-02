"""Generated from Smithy shape ``com.amazonaws.fsx#DataRepositoryTaskStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.failed_count
    import capo_fsx.types.last_updated_time
    import capo_fsx.types.released_capacity
    import capo_fsx.types.succeeded_count
    import capo_fsx.types.total_count


class DataRepositoryTaskStatus(TypedDict, closed=True):
    total_count: NotRequired["capo_fsx.types.total_count.TotalCount"]
    """<p>The total number of files that the task will process. While a task is executing, the sum of <code>SucceededCount</code> plus <code>FailedCount</code> may not equal <code>TotalCount</code>. When the task is complete, <code>TotalCount</code> equals the sum of <code>SucceededCount</code> plus <code>FailedCount</code>.</p>"""
    succeeded_count: NotRequired["capo_fsx.types.succeeded_count.SucceededCount"]
    """<p>A running total of the number of files that the task has successfully processed.</p>"""
    failed_count: NotRequired["capo_fsx.types.failed_count.FailedCount"]
    """<p>A running total of the number of files that the task failed to process.</p>"""
    last_updated_time: NotRequired["capo_fsx.types.last_updated_time.LastUpdatedTime"]
    """<p>The time at which the task status was last updated.</p>"""
    released_capacity: NotRequired["capo_fsx.types.released_capacity.ReleasedCapacity"]
    """<p>The total amount of data, in GiB, released by an Amazon File Cache AUTO_RELEASE_DATA task that automatically releases files from the cache.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataRepositoryTaskStatus:
    out: DataRepositoryTaskStatus = {}  # type: ignore[typeddict-item]
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    if data.get("SucceededCount") is not None:
        out["succeeded_count"] = data["SucceededCount"]
    if data.get("FailedCount") is not None:
        out["failed_count"] = data["FailedCount"]
    if data.get("LastUpdatedTime") is not None:
        import capo_fsx.types.last_updated_time

        out["last_updated_time"] = (
            capo_fsx.types.last_updated_time._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    if data.get("ReleasedCapacity") is not None:
        out["released_capacity"] = data["ReleasedCapacity"]
    return out
