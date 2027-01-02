"""Generated from Smithy shape ``com.amazonaws.glue#PartitionError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.error_detail
    import capo_glue.types.value_string_list


class PartitionError(TypedDict, closed=True):
    partition_values: NotRequired["capo_glue.types.value_string_list.ValueStringList"]
    """<p>The values that define the partition.</p>"""
    error_detail: NotRequired["capo_glue.types.error_detail.ErrorDetail"]
    """<p>The details about the partition error.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PartitionError:
    out: PartitionError = {}  # type: ignore[typeddict-item]
    if data.get("PartitionValues") is not None:
        import capo_glue.types.value_string_list

        out["partition_values"] = (
            capo_glue.types.value_string_list._deserialize_aws_json_1_1(
                data["PartitionValues"]
            )
        )
    if data.get("ErrorDetail") is not None:
        import capo_glue.types.error_detail

        out["error_detail"] = capo_glue.types.error_detail._deserialize_aws_json_1_1(
            data["ErrorDetail"]
        )
    return out
