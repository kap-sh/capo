"""Generated from Smithy shape ``com.amazonaws.opensearch#GetDomainMaintenanceStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.request_id


class GetDomainMaintenanceStatusRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain.</p>"""
    maintenance_id: "capo_opensearch.types.request_id.RequestId"
    """<p>The request ID of the maintenance action.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDomainMaintenanceStatusRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDomainMaintenanceStatusRequest:
    out: GetDomainMaintenanceStatusRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("MaintenanceId") is not None:
        out["maintenance_id"] = data["MaintenanceId"]
    else:
        out["maintenance_id"] = ""
    return out
