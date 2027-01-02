"""Generated from Smithy shape ``com.amazonaws.medialive#CreateMultiplexProgramResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.multiplex_program


class CreateMultiplexProgramResponse(TypedDict, closed=True):
    multiplex_program: NotRequired[
        "capo_medialive.types.multiplex_program.MultiplexProgram"
    ]
    """The newly created multiplex program."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMultiplexProgramResponse:
    out: CreateMultiplexProgramResponse = {}  # type: ignore[typeddict-item]
    if data.get("multiplexProgram") is not None:
        import capo_medialive.types.multiplex_program

        out["multiplex_program"] = (
            capo_medialive.types.multiplex_program._deserialize_json(
                data["multiplexProgram"]
            )
        )
    return out
