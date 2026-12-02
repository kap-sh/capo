"""Generated from Smithy shape ``com.amazonaws.glue#GetGlossaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.created_at
    import capo_glue.types.glossary_id
    import capo_glue.types.glossary_name
    import capo_glue.types.metadata_description
    import capo_glue.types.updated_at


class GetGlossaryResponse(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.glossary_id.GlossaryId"]
    """<p>The unique identifier of the glossary.</p>"""
    name: NotRequired["capo_glue.types.glossary_name.GlossaryName"]
    """<p>The name of the glossary.</p>"""
    description: NotRequired["capo_glue.types.metadata_description.MetadataDescription"]
    """<p>The description of the glossary.</p>"""
    created_at: NotRequired["capo_glue.types.created_at.CreatedAt"]
    """<p>The timestamp at which the glossary was created.</p>"""
    updated_at: NotRequired["capo_glue.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the glossary was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetGlossaryResponse) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "created_at" in value:
        import capo_glue.types.created_at

        out["CreatedAt"] = capo_glue.types.created_at.serialize_aws_json_1_1(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_glue.types.updated_at

        out["UpdatedAt"] = capo_glue.types.updated_at.serialize_aws_json_1_1(
            value["updated_at"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetGlossaryResponse:
    out: GetGlossaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_glue.types.created_at

        out["created_at"] = capo_glue.types.created_at.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_glue.types.updated_at

        out["updated_at"] = capo_glue.types.updated_at.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
