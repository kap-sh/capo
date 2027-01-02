"""Generated from Smithy shape ``com.amazonaws.bedrock#DeleteCustomModelDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.custom_model_deployment_identifier


class DeleteCustomModelDeploymentRequest(TypedDict, closed=True):
    custom_model_deployment_identifier: "capo_bedrock.types.custom_model_deployment_identifier.CustomModelDeploymentIdentifier"
    """<p>The Amazon Resource Name (ARN) or name of the custom model deployment to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCustomModelDeploymentRequest) -> dict:
    out: dict = {}
    return out
