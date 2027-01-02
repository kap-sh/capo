"""Generated from Smithy shape ``com.amazonaws.amplify#GetAppRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id


class GetAppRequest(TypedDict, closed=True):
    app_id: "capo_amplify.types.app_id.AppId"
    """<p>The unique ID for an Amplify app. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAppRequest) -> dict:
    out: dict = {}
    return out
