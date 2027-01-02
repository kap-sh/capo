"""Generated from Smithy shape ``com.amazonaws.appintegrations#GetEventIntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.name


class GetEventIntegrationRequest(TypedDict, closed=True):
    name: "capo_appintegrations.types.name.Name"
    """<p>The name of the event integration. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEventIntegrationRequest) -> dict:
    out: dict = {}
    return out
