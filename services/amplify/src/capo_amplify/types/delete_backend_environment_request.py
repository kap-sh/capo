"""Generated from Smithy shape ``com.amazonaws.amplify#DeleteBackendEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id
    import capo_amplify.types.environment_name


class DeleteBackendEnvironmentRequest(TypedDict, closed=True):
    app_id: "capo_amplify.types.app_id.AppId"
    """<p>The unique ID of an Amplify app. </p>"""
    environment_name: "capo_amplify.types.environment_name.EnvironmentName"
    """<p>The name of a backend environment of an Amplify app. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteBackendEnvironmentRequest) -> dict:
    out: dict = {}
    return out
