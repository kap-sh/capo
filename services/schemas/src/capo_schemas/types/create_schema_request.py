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
def serialize_json(value: CreateSchemaRequest) -> dict:
    out: dict = {}
    if "content" in value:
        out["Content"] = value["content"]
    if "description" in value:
        out["Description"] = value["description"]
    if "tags" in value:
        import capo_schemas.types.tags

        out["tags"] = capo_schemas.types.tags.serialize_json(value["tags"])
    if "type" in value:
        import capo_schemas.types.type

        out["Type"] = capo_schemas.types.type.serialize_json(value["type"])
    return out


def deserialize_json(data: dict) -> CreateSchemaRequest:
    out: CreateSchemaRequest = {}  # type: ignore[typeddict-item]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    else:
        out["registry_name"] = ""
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    else:
        out["schema_name"] = ""
    if data.get("tags") is not None:
        import capo_schemas.types.tags

        out["tags"] = capo_schemas.types.tags.deserialize_json(data["tags"])
    if data.get("Type") is not None:
        import capo_schemas.types.type

        out["type"] = capo_schemas.types.type.deserialize_json(data["Type"])
    return out
