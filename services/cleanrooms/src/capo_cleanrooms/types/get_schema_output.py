"""Generated from Smithy shape ``com.amazonaws.cleanrooms#GetSchemaOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.schema


class GetSchemaOutput(TypedDict, closed=True):
    schema: "capo_cleanrooms.types.schema.Schema"
    """<p>The entire schema object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSchemaOutput:
    out: GetSchemaOutput = {}  # type: ignore[typeddict-item]
    if data.get("schema") is not None:
        import capo_cleanrooms.types.schema

        out["schema"] = capo_cleanrooms.types.schema._deserialize_json(data["schema"])
    else:
        raise DeserializationError("GetSchemaOutput.schema required")
    return out
