"""Generated from Smithy shape ``com.amazonaws.cognitosync#GetCognitoEventsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.events


class GetCognitoEventsResponse(TypedDict, closed=True):
    events: NotRequired["capo_cognito_sync.types.events.Events"]
    """<p>The Cognito Events returned from the GetCognitoEvents request</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCognitoEventsResponse:
    out: GetCognitoEventsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Events") is not None:
        import capo_cognito_sync.types.events

        out["events"] = capo_cognito_sync.types.events._deserialize_json(data["Events"])
    return out
