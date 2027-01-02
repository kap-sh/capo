"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateMultiplexProgramRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.multiplex_program_settings


class UpdateMultiplexProgramRequest(TypedDict, closed=True):
    multiplex_id: "capo_medialive.types.__string.__string"
    """The ID of the multiplex of the program to update."""
    multiplex_program_settings: NotRequired[
        "capo_medialive.types.multiplex_program_settings.MultiplexProgramSettings"
    ]
    """The new settings for a multiplex program."""
    program_name: "capo_medialive.types.__string.__string"
    """The name of the program to update."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMultiplexProgramRequest) -> dict:
    out: dict = {}
    if "multiplex_program_settings" in value:
        import capo_medialive.types.multiplex_program_settings

        out["multiplexProgramSettings"] = (
            capo_medialive.types.multiplex_program_settings._serialize_json(
                value["multiplex_program_settings"]
            )
        )
    return out
