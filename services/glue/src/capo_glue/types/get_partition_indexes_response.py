"""Generated from Smithy shape ``com.amazonaws.glue#GetPartitionIndexesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.partition_index_descriptor_list
    import capo_glue.types.token


class GetPartitionIndexesResponse(TypedDict, closed=True):
    partition_index_descriptor_list: NotRequired[
        "capo_glue.types.partition_index_descriptor_list.PartitionIndexDescriptorList"
    ]
    """<p>A list of index descriptors.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, present if the current list segment is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPartitionIndexesResponse:
    out: GetPartitionIndexesResponse = {}  # type: ignore[typeddict-item]
    if data.get("PartitionIndexDescriptorList") is not None:
        import capo_glue.types.partition_index_descriptor_list

        out["partition_index_descriptor_list"] = (
            capo_glue.types.partition_index_descriptor_list._deserialize_aws_json_1_1(
                data["PartitionIndexDescriptorList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
