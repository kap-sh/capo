"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AnalyzableServerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.string


class AnalyzableServerSummary(TypedDict, closed=True):
    hostname: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """The host name of the analyzable server."""
    ip_address: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """The ip address of the analyzable server."""
    source: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """The data source of the analyzable server."""
    vm_id: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """The virtual machine id of the analyzable server."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyzableServerSummary:
    out: AnalyzableServerSummary = {}  # type: ignore[typeddict-item]
    if data.get("hostname") is not None:
        out["hostname"] = data["hostname"]
    if data.get("ipAddress") is not None:
        out["ip_address"] = data["ipAddress"]
    if data.get("source") is not None:
        out["source"] = data["source"]
    if data.get("vmId") is not None:
        out["vm_id"] = data["vmId"]
    return out
