"""Generated from Smithy shape ``com.amazonaws.workspacesweb#GetUserSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class GetUserSettingsRequest(TypedDict, closed=True):
    user_settings_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the user settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetUserSettingsRequest) -> dict:
    out: dict = {}
    return out
