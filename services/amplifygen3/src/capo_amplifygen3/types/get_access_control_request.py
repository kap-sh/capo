"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetAccessControlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_name


class GetAccessControlRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAccessControlRequest) -> dict:
    out: dict = {}
    return out
