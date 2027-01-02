"""Generated from Smithy shape ``com.amazonaws.medialive#ListMultiplexesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_multiplex_summary
    import capo_medialive.types.__string


class ListMultiplexesResponse(TypedDict, closed=True):
    multiplexes: NotRequired[
        "capo_medialive.types.__list_of_multiplex_summary.__listOfMultiplexSummary"
    ]
    """List of multiplexes."""
    next_token: NotRequired["capo_medialive.types.__string.__string"]
    """Token for the next ListMultiplexes request."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMultiplexesResponse:
    out: ListMultiplexesResponse = {}  # type: ignore[typeddict-item]
    if data.get("multiplexes") is not None:
        import capo_medialive.types.__list_of_multiplex_summary

        out["multiplexes"] = (
            capo_medialive.types.__list_of_multiplex_summary._deserialize_json(
                data["multiplexes"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
