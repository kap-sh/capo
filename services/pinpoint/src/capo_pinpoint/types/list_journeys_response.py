"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListJourneysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.journeys_response


class ListJourneysResponse(TypedDict, closed=True):
    journeys_response: NotRequired[
        "capo_pinpoint.types.journeys_response.JourneysResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJourneysResponse:
    out: ListJourneysResponse = {}  # type: ignore[typeddict-item]
    if data.get("JourneysResponse") is not None:
        import capo_pinpoint.types.journeys_response

        out["journeys_response"] = (
            capo_pinpoint.types.journeys_response._deserialize_json(
                data["JourneysResponse"]
            )
        )
    return out
