"""Generated from Smithy shape ``com.amazonaws.workspacesweb#DeleteBrowserSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class DeleteBrowserSettingsRequest(TypedDict, closed=True):
    browser_settings_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the browser settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteBrowserSettingsRequest) -> dict:
    out: dict = {}
    return out
