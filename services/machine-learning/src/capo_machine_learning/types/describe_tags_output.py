"""Generated from Smithy shape ``com.amazonaws.machinelearning#DescribeTagsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.entity_id
    import capo_machine_learning.types.tag_list
    import capo_machine_learning.types.taggable_resource_type


class DescribeTagsOutput(TypedDict, closed=True):
    resource_id: NotRequired["capo_machine_learning.types.entity_id.EntityId"]
    """<p>The ID of the tagged ML object.</p>"""
    resource_type: NotRequired[
        "capo_machine_learning.types.taggable_resource_type.TaggableResourceType"
    ]
    """<p>The type of the tagged ML object.</p>"""
    tags: NotRequired["capo_machine_learning.types.tag_list.TagList"]
    """<p>A list of tags associated with the ML object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTagsOutput:
    out: DescribeTagsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        import capo_machine_learning.types.taggable_resource_type

        out["resource_type"] = (
            capo_machine_learning.types.taggable_resource_type._deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    if data.get("Tags") is not None:
        import capo_machine_learning.types.tag_list

        out["tags"] = capo_machine_learning.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
