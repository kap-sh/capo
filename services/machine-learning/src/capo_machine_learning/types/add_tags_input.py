"""Generated from Smithy shape ``com.amazonaws.machinelearning#AddTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.entity_id
    import capo_machine_learning.types.tag_list
    import capo_machine_learning.types.taggable_resource_type


class AddTagsInput(TypedDict, closed=True):
    tags: "capo_machine_learning.types.tag_list.TagList"
    """<p>The key-value pairs to use to create tags. If you specify a key without specifying a value, Amazon ML creates a tag with the specified key and a value of null.</p>"""
    resource_id: "capo_machine_learning.types.entity_id.EntityId"
    """<p>The ID of the ML object to tag. For example, <code>exampleModelId</code>.</p>"""
    resource_type: (
        "capo_machine_learning.types.taggable_resource_type.TaggableResourceType"
    )
    """<p>The type of the ML object to tag.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddTagsInput) -> dict:
    out: dict = {}
    import capo_machine_learning.types.tag_list

    out["Tags"] = capo_machine_learning.types.tag_list._serialize_aws_json_1_1(
        value["tags"]
    )
    out["ResourceId"] = value["resource_id"]
    import capo_machine_learning.types.taggable_resource_type

    out["ResourceType"] = (
        capo_machine_learning.types.taggable_resource_type._serialize_aws_json_1_1(
            value["resource_type"]
        )
    )
    return out
