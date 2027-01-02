"""Generated from Smithy shape ``com.amazonaws.appintegrations#CreateEventIntegrationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.arn


class CreateEventIntegrationResponse(TypedDict, closed=True):
    event_integration_arn: NotRequired["capo_appintegrations.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the event integration. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateEventIntegrationResponse:
    out: CreateEventIntegrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventIntegrationArn") is not None:
        out["event_integration_arn"] = data["EventIntegrationArn"]
    return out
