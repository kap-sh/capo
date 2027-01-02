"""Generated from Smithy shape ``com.amazonaws.cognitosync#SetCognitoEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.events
    import capo_cognito_sync.types.identity_pool_id


class SetCognitoEventsRequest(TypedDict, closed=True):
    identity_pool_id: "capo_cognito_sync.types.identity_pool_id.IdentityPoolId"
    """<p>The Cognito Identity Pool to use when configuring Cognito Events</p>"""
    events: "capo_cognito_sync.types.events.Events"
    """<p>The events to configure</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SetCognitoEventsRequest) -> dict:
    out: dict = {}
    import capo_cognito_sync.types.events

    out["Events"] = capo_cognito_sync.types.events._serialize_json(value["events"])
    return out
