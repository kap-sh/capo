"""Generated from Smithy shape ``com.amazonaws.glue#UpdateGlossaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.glossary_id
    import capo_glue.types.glossary_name
    import capo_glue.types.metadata_description


class UpdateGlossaryResponse(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.glossary_id.GlossaryId"]
    """<p>The unique identifier of the glossary.</p>"""
    name: NotRequired["capo_glue.types.glossary_name.GlossaryName"]
    """<p>The name of the glossary.</p>"""
    description: NotRequired["capo_glue.types.metadata_description.MetadataDescription"]
    """<p>The description of the glossary.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateGlossaryResponse:
    out: UpdateGlossaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
