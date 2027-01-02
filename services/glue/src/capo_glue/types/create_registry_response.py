"""Generated from Smithy shape ``com.amazonaws.glue#CreateRegistryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.description_string
    import capo_glue.types.glue_resource_arn
    import capo_glue.types.schema_registry_name_string
    import capo_glue.types.tags_map


class CreateRegistryResponse(TypedDict, closed=True):
    registry_arn: NotRequired["capo_glue.types.glue_resource_arn.GlueResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the newly created registry.</p>"""
    registry_name: NotRequired[
        "capo_glue.types.schema_registry_name_string.SchemaRegistryNameString"
    ]
    """<p>The name of the registry.</p>"""
    description: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>A description of the registry.</p>"""
    tags: NotRequired["capo_glue.types.tags_map.TagsMap"]
    """<p>The tags for the registry.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRegistryResponse:
    out: CreateRegistryResponse = {}  # type: ignore[typeddict-item]
    if data.get("RegistryArn") is not None:
        out["registry_arn"] = data["RegistryArn"]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Tags") is not None:
        import capo_glue.types.tags_map

        out["tags"] = capo_glue.types.tags_map._deserialize_aws_json_1_1(data["Tags"])
    return out
