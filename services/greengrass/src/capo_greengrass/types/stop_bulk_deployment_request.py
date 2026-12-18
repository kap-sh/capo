"""Generated from Smithy shape ``com.amazonaws.greengrass#StopBulkDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class StopBulkDeploymentRequest(TypedDict, closed=True):
    bulk_deployment_id: "capo_greengrass.types.__string.__string"
    """The ID of the bulk deployment."""


# --- restJson1 ser/de ---
def serialize_json(value: StopBulkDeploymentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StopBulkDeploymentRequest:
    out: StopBulkDeploymentRequest = {}  # type: ignore[typeddict-item]
    if data.get("BulkDeploymentId") is not None:
        out["bulk_deployment_id"] = data["BulkDeploymentId"]
    else:
        out["bulk_deployment_id"] = ""
    return out
