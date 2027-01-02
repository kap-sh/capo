"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateConfiguredTableOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table


class UpdateConfiguredTableOutput(TypedDict, closed=True):
    configured_table: "capo_cleanrooms.types.configured_table.ConfiguredTable"
    """<p>The updated configured table.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConfiguredTableOutput:
    out: UpdateConfiguredTableOutput = {}  # type: ignore[typeddict-item]
    if data.get("configuredTable") is not None:
        import capo_cleanrooms.types.configured_table

        out["configured_table"] = (
            capo_cleanrooms.types.configured_table._deserialize_json(
                data["configuredTable"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateConfiguredTableOutput.configured_table required"
        )
    return out
