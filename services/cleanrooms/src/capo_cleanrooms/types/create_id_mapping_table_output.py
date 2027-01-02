"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CreateIdMappingTableOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.id_mapping_table


class CreateIdMappingTableOutput(TypedDict, closed=True):
    id_mapping_table: "capo_cleanrooms.types.id_mapping_table.IdMappingTable"
    """<p>The ID mapping table that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateIdMappingTableOutput:
    out: CreateIdMappingTableOutput = {}  # type: ignore[typeddict-item]
    if data.get("idMappingTable") is not None:
        import capo_cleanrooms.types.id_mapping_table

        out["id_mapping_table"] = (
            capo_cleanrooms.types.id_mapping_table._deserialize_json(
                data["idMappingTable"]
            )
        )
    else:
        raise DeserializationError(
            "CreateIdMappingTableOutput.id_mapping_table required"
        )
    return out
