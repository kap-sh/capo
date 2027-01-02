"""Generated from Smithy shape ``com.amazonaws.appintegrations#UpdateEventIntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.description
    import capo_appintegrations.types.name


class UpdateEventIntegrationRequest(TypedDict, closed=True):
    name: "capo_appintegrations.types.name.Name"
    """<p>The name of the event integration.</p>"""
    description: NotRequired["capo_appintegrations.types.description.Description"]
    """<p>The description of the event integration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateEventIntegrationRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    return out
