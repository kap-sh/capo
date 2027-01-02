"""Generated from Smithy shape ``com.amazonaws.appconfig#DeleteApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.name


class DeleteApplicationRequest(TypedDict, closed=True):
    application_id: "capo_appconfig.types.name.Name"
    """<p>The ID of the application to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteApplicationRequest) -> dict:
    out: dict = {}
    return out
