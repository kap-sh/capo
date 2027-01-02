"""Generated from Smithy shape ``com.amazonaws.opensearch#RollbackServiceSoftwareOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.string


class RollbackServiceSoftwareOptions(TypedDict, closed=True):
    current_version: NotRequired["capo_opensearch.types.string.String"]
    """<p>The current service software version on the domain.</p>"""
    new_version: NotRequired["capo_opensearch.types.string.String"]
    """<p>The service software version that the domain will roll back to.</p>"""
    rollback_available: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether a service software rollback is available for the domain.</p>"""
    description: NotRequired["capo_opensearch.types.string.String"]
    """<p>A description of the rollback status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RollbackServiceSoftwareOptions:
    out: RollbackServiceSoftwareOptions = {}  # type: ignore[typeddict-item]
    if data.get("CurrentVersion") is not None:
        out["current_version"] = data["CurrentVersion"]
    if data.get("NewVersion") is not None:
        out["new_version"] = data["NewVersion"]
    if data.get("RollbackAvailable") is not None:
        out["rollback_available"] = data["RollbackAvailable"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
