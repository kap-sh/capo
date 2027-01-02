"""Generated from Smithy shape ``com.amazonaws.medialive#ListMultiplexProgramsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_multiplex_program_summary
    import capo_medialive.types.__string


class ListMultiplexProgramsResponse(TypedDict, closed=True):
    multiplex_programs: NotRequired[
        "capo_medialive.types.__list_of_multiplex_program_summary.__listOfMultiplexProgramSummary"
    ]
    """List of multiplex programs."""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """Token for the next ListMultiplexProgram request."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMultiplexProgramsResponse:
    out: ListMultiplexProgramsResponse = {}  # type: ignore[typeddict-item]
    if data.get("multiplexPrograms") is not None:
        import capo_medialive.types.__list_of_multiplex_program_summary

        out["multiplex_programs"] = (
            capo_medialive.types.__list_of_multiplex_program_summary._deserialize_json(
                data["multiplexPrograms"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
