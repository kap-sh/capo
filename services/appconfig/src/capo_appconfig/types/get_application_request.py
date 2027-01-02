"""Generated from Smithy shape ``com.amazonaws.appconfig#GetApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.name


class GetApplicationRequest(TypedDict, closed=True):
    application_id: "capo_appconfig.types.name.Name"
    """<p>The ID of the application you want to get.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetApplicationRequest) -> dict:
    out: dict = {}
    return out
