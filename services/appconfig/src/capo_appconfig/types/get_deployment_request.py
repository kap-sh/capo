"""Generated from Smithy shape ``com.amazonaws.appconfig#GetDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.integer
    import capo_appconfig.types.name


class GetDeploymentRequest(TypedDict, closed=True):
    application_id: "capo_appconfig.types.name.Name"
    """<p>The ID of the application that includes the deployment you want to get. </p>"""
    environment_id: "capo_appconfig.types.name.Name"
    """<p>The ID of the environment that includes the deployment you want to get. </p>"""
    deployment_number: "capo_appconfig.types.integer.Integer"
    """<p>The sequence number of the deployment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDeploymentRequest) -> dict:
    out: dict = {}
    return out
