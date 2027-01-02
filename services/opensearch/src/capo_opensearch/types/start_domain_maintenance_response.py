"""Generated from Smithy shape ``com.amazonaws.opensearch#StartDomainMaintenanceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.request_id


class StartDomainMaintenanceResponse(TypedDict, closed=True):
    maintenance_id: NotRequired["capo_opensearch.types.request_id.RequestId"]
    """<p>The request ID of requested action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartDomainMaintenanceResponse:
    out: StartDomainMaintenanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("MaintenanceId") is not None:
        out["maintenance_id"] = data["MaintenanceId"]
    return out
