"""Generated from Smithy shape ``com.amazonaws.glue#BatchUpdatePartitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.batch_update_partition_failure_list


class BatchUpdatePartitionResponse(TypedDict, closed=True):
    errors: NotRequired[
        "capo_glue.types.batch_update_partition_failure_list.BatchUpdatePartitionFailureList"
    ]
    """<p>The errors encountered when trying to update the requested partitions. A list of <code>BatchUpdatePartitionFailureEntry</code> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchUpdatePartitionResponse:
    out: BatchUpdatePartitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_glue.types.batch_update_partition_failure_list

        out["errors"] = (
            capo_glue.types.batch_update_partition_failure_list._deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    return out
