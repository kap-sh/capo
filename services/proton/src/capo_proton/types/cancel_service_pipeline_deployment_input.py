"""Generated from Smithy shape ``com.amazonaws.proton#CancelServicePipelineDeploymentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.resource_name


class CancelServicePipelineDeploymentInput(TypedDict, closed=True):
    service_name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the service with the service pipeline deployment to cancel.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CancelServicePipelineDeploymentInput) -> dict:
    out: dict = {}
    out["serviceName"] = value["service_name"]
    return out
