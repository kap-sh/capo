"""Generated from Smithy shape ``com.amazonaws.finspacedata#SchemaUnion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.schema_definition


class SchemaUnion(TypedDict, closed=True):
    tabular_schema_config: NotRequired[
        "capo_finspace_data.types.schema_definition.SchemaDefinition"
    ]
    """<p>The configuration for a schema on a tabular Dataset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SchemaUnion) -> dict:
    out: dict = {}
    if "tabular_schema_config" in value:
        import capo_finspace_data.types.schema_definition

        out["tabularSchemaConfig"] = (
            capo_finspace_data.types.schema_definition._serialize_json(
                value["tabular_schema_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SchemaUnion:
    out: SchemaUnion = {}  # type: ignore[typeddict-item]
    if data.get("tabularSchemaConfig") is not None:
        import capo_finspace_data.types.schema_definition

        out["tabular_schema_config"] = (
            capo_finspace_data.types.schema_definition._deserialize_json(
                data["tabularSchemaConfig"]
            )
        )
    return out
