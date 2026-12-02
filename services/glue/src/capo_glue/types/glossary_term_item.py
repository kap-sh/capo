"""Generated from Smithy shape ``com.amazonaws.glue#GlossaryTermItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.created_at
    import capo_glue.types.glossary_term_id
    import capo_glue.types.glossary_term_name
    import capo_glue.types.glossary_term_short_description
    import capo_glue.types.updated_at


class GlossaryTermItem(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.glossary_term_id.GlossaryTermId"]
    """<p>The unique identifier of the glossary term.</p>"""
    name: NotRequired["capo_glue.types.glossary_term_name.GlossaryTermName"]
    """<p>The name of the glossary term.</p>"""
    short_description: NotRequired[
        "capo_glue.types.glossary_term_short_description.GlossaryTermShortDescription"
    ]
    """<p>The short description of the glossary term.</p>"""
    created_at: NotRequired["capo_glue.types.created_at.CreatedAt"]
    """<p>The timestamp at which the glossary term was created.</p>"""
    updated_at: NotRequired["capo_glue.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the glossary term was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GlossaryTermItem) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "name" in value:
        out["Name"] = value["name"]
    if "short_description" in value:
        out["ShortDescription"] = value["short_description"]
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


def deserialize_aws_json_1_1(data: dict) -> GlossaryTermItem:
    out: GlossaryTermItem = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ShortDescription") is not None:
        out["short_description"] = data["ShortDescription"]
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
