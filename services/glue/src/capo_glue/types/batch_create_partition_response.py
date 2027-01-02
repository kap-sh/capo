"""Generated from Smithy shape ``com.amazonaws.glue#BatchCreatePartitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.partition_errors


class BatchCreatePartitionResponse(TypedDict, closed=True):
    errors: NotRequired["capo_glue.types.partition_errors.PartitionErrors"]
    """<p>The errors encountered when trying to create the requested partitions.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchCreatePartitionResponse:
    out: BatchCreatePartitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_glue.types.partition_errors

        out["errors"] = capo_glue.types.partition_errors._deserialize_aws_json_1_1(
            data["Errors"]
        )
    return out
