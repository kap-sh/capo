"""Generated from Smithy shape ``com.amazonaws.amplify#GetBackendEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id
    import capo_amplify.types.environment_name


class GetBackendEnvironmentRequest(TypedDict, closed=True):
    app_id: "capo_amplify.types.app_id.AppId"
    """<p>The unique id for an Amplify app. </p>"""
    environment_name: "capo_amplify.types.environment_name.EnvironmentName"
    """<p>The name for the backend environment. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetBackendEnvironmentRequest) -> dict:
    out: dict = {}
    return out
