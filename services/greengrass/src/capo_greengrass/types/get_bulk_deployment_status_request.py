"""Generated from Smithy shape ``com.amazonaws.greengrass#GetBulkDeploymentStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetBulkDeploymentStatusRequest(TypedDict, closed=True):
    bulk_deployment_id: "capo_greengrass.types.__string.__string"
    """The ID of the bulk deployment."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetBulkDeploymentStatusRequest) -> dict:
    out: dict = {}
    return out
