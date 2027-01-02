"""Generated from Smithy shape ``com.amazonaws.glue#GetUnfilteredPartitionsMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.token
    import capo_glue.types.unfiltered_partition_list


class GetUnfilteredPartitionsMetadataResponse(TypedDict, closed=True):
    unfiltered_partitions: NotRequired[
        "capo_glue.types.unfiltered_partition_list.UnfilteredPartitionList"
    ]
    """<p>A list of requested partitions.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, if the returned list of partitions does not include the last one.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetUnfilteredPartitionsMetadataResponse:
    out: GetUnfilteredPartitionsMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("UnfilteredPartitions") is not None:
        import capo_glue.types.unfiltered_partition_list

        out["unfiltered_partitions"] = (
            capo_glue.types.unfiltered_partition_list._deserialize_aws_json_1_1(
                data["UnfilteredPartitions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
