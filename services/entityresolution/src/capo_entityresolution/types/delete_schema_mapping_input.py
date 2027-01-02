"""Generated from Smithy shape ``com.amazonaws.entityresolution#DeleteSchemaMappingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.entity_name


class DeleteSchemaMappingInput(TypedDict, closed=True):
    schema_name: "capo_entityresolution.types.entity_name.EntityName"
    """<p>The name of the schema to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSchemaMappingInput) -> dict:
    out: dict = {}
    return out
