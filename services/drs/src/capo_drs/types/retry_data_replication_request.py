"""Generated from Smithy shape ``com.amazonaws.drs#RetryDataReplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_drs.types.source_server_id


class RetryDataReplicationRequest(TypedDict, closed=True):
    source_server_id: "capo_drs.types.source_server_id.SourceServerID"
    """<p>The ID of the Source Server whose data replication should be retried.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RetryDataReplicationRequest) -> dict:
    out: dict = {}
    out["sourceServerID"] = value["source_server_id"]
    return out
