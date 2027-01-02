"""Generated from Smithy shape ``com.amazonaws.amplifybackend#RemoveBackendConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class RemoveBackendConfigRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoveBackendConfigRequest) -> dict:
    out: dict = {}
    return out
