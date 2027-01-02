"""Generated from Smithy shape ``com.amazonaws.appconfig#GetEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.name


class GetEnvironmentRequest(TypedDict, closed=True):
    application_id: "capo_appconfig.types.name.Name"
    """<p>The ID of the application that includes the environment you want to get.</p>"""
    environment_id: "capo_appconfig.types.name.Name"
    """<p>The ID of the environment that you want to get.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEnvironmentRequest) -> dict:
    out: dict = {}
    return out
