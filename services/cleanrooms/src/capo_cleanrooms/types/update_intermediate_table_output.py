"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateIntermediateTableOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.intermediate_table


class UpdateIntermediateTableOutput(TypedDict, closed=True):
    intermediate_table: "capo_cleanrooms.types.intermediate_table.IntermediateTable"
    """<p>The updated intermediate table.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateIntermediateTableOutput:
    out: UpdateIntermediateTableOutput = {}  # type: ignore[typeddict-item]
    if data.get("intermediateTable") is not None:
        import capo_cleanrooms.types.intermediate_table

        out["intermediate_table"] = (
            capo_cleanrooms.types.intermediate_table._deserialize_json(
                data["intermediateTable"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateIntermediateTableOutput.intermediate_table required"
        )
    return out


def _redact_sensitive(value: UpdateIntermediateTableOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "intermediate_table" in value:
        import capo_cleanrooms.types.intermediate_table

        out["intermediate_table"] = (
            capo_cleanrooms.types.intermediate_table._redact_sensitive(
                value["intermediate_table"]
            )
        )
    return out
