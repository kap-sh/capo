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
def _serialize_json(value: GetDomainMaintenanceStatusRequest) -> dict:
    out: dict = {}
    return out
