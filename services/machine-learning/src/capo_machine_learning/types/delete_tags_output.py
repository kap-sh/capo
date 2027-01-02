"""Generated from Smithy shape ``com.amazonaws.machinelearning#DeleteTagsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.entity_id
    import capo_machine_learning.types.taggable_resource_type


class DeleteTagsOutput(TypedDict, closed=True):
    resource_id: NotRequired["capo_machine_learning.types.entity_id.EntityId"]
    """<p>The ID of the ML object from which tags were deleted.</p>"""
    resource_type: NotRequired[
        "capo_machine_learning.types.taggable_resource_type.TaggableResourceType"
    ]
    """<p>The type of the ML object from which tags were deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteTagsOutput:
    out: DeleteTagsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        import capo_machine_learning.types.taggable_resource_type

        out["resource_type"] = (
            capo_machine_learning.types.taggable_resource_type._deserialize_aws_json_1_1(
                data["ResourceType"]
            )
        )
    return out
