"""Generated from Smithy shape ``com.amazonaws.entityresolution#GetSchemaMappingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.entity_name


class GetSchemaMappingInput(TypedDict, closed=True):
    schema_name: "capo_entityresolution.types.entity_name.EntityName"
    """<p>The name of the schema to be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSchemaMappingInput) -> dict:
    out: dict = {}
    return out
