"""Generated from Smithy shape ``com.amazonaws.schemas#CreateSchemaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string
    import capo_schemas.types.__string_min0_max256
    import capo_schemas.types.__string_min1_max100000
    import capo_schemas.types.tags
    import capo_schemas.types.type


class CreateSchemaRequest(TypedDict, closed=True):
    content: NotRequired[
        "capo_schemas.types.__string_min1_max100000.__stringMin1Max100000"
    ]
    """<p>The source of the schema definition.</p>"""
    description: NotRequired[
        "capo_schemas.types.__string_min0_max256.__stringMin0Max256"
    ]
    """<p>A description of the schema.</p>"""
    registry_name: "capo_schemas.types.__string.__string"
    """<p>The name of the registry.</p>"""
    schema_name: "capo_schemas.types.__string.__string"
    """<p>The name of the schema.</p>"""
    tags: NotRequired["capo_schemas.types.tags.Tags"]
    """<p>Tags associated with the schema.</p>"""
    type: NotRequired["capo_schemas.types.type.Type"]
    """<p>The type of schema.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateSchemaRequest) -> dict:
    out: dict = {}
    if "content" in value:
        out["Content"] = value["content"]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_schemas.types.tags

        out["tags"] = capo_schemas.types.tags._serialize_json(value["tags"])
    if "type" in value:
        import capo_schemas.types.type

        out["Type"] = capo_schemas.types.type._serialize_json(value["type"])
    return out
