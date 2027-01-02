"""Generated from Smithy shape ``com.amazonaws.proton#CancelServiceInstanceDeploymentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_proton.types.resource_name


class CancelServiceInstanceDeploymentInput(TypedDict, closed=True):
    service_instance_name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the service instance with the deployment to cancel.</p>"""
    service_name: "capo_proton.types.resource_name.ResourceName"
    """<p>The name of the service with the service instance deployment to cancel.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CancelServiceInstanceDeploymentInput) -> dict:
    out: dict = {}
    out["serviceInstanceName"] = value["service_instance_name"]
    out["serviceName"] = value["service_name"]
    return out
