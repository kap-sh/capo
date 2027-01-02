"""Generated from Smithy shape ``com.amazonaws.glue#GetPartitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.partition_list
    import capo_glue.types.token


class GetPartitionsResponse(TypedDict, closed=True):
    partitions: NotRequired["capo_glue.types.partition_list.PartitionList"]
    """<p>A list of requested partitions.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if the returned list of partitions does not include the last one.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPartitionsResponse:
    out: GetPartitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Partitions") is not None:
        import capo_glue.types.partition_list

        out["partitions"] = capo_glue.types.partition_list._deserialize_aws_json_1_1(
            data["Partitions"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
