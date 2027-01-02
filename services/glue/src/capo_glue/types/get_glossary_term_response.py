"""Generated from Smithy shape ``com.amazonaws.glue#GetGlossaryTermResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.created_at
    import capo_glue.types.glossary_id
    import capo_glue.types.glossary_term_id
    import capo_glue.types.glossary_term_long_description
    import capo_glue.types.glossary_term_name
    import capo_glue.types.glossary_term_short_description
    import capo_glue.types.updated_at


class GetGlossaryTermResponse(TypedDict, closed=True):
    id: NotRequired["capo_glue.types.glossary_term_id.GlossaryTermId"]
    """<p>The unique identifier of the glossary term.</p>"""
    glossary_id: NotRequired["capo_glue.types.glossary_id.GlossaryId"]
    """<p>The unique identifier of the glossary containing this term.</p>"""
    name: NotRequired["capo_glue.types.glossary_term_name.GlossaryTermName"]
    """<p>The name of the glossary term.</p>"""
    short_description: NotRequired[
        "capo_glue.types.glossary_term_short_description.GlossaryTermShortDescription"
    ]
    """<p>The short description of the glossary term.</p>"""
    long_description: NotRequired[
        "capo_glue.types.glossary_term_long_description.GlossaryTermLongDescription"
    ]
    """<p>The long description of the glossary term.</p>"""
    created_at: NotRequired["capo_glue.types.created_at.CreatedAt"]
    """<p>The timestamp at which the glossary term was created.</p>"""
    updated_at: NotRequired["capo_glue.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the glossary term was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetGlossaryTermResponse:
    out: GetGlossaryTermResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("GlossaryId") is not None:
        out["glossary_id"] = data["GlossaryId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ShortDescription") is not None:
        out["short_description"] = data["ShortDescription"]
    if data.get("LongDescription") is not None:
        out["long_description"] = data["LongDescription"]
    if data.get("CreatedAt") is not None:
        import capo_glue.types.created_at

        out["created_at"] = capo_glue.types.created_at._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_glue.types.updated_at

        out["updated_at"] = capo_glue.types.updated_at._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    return out
