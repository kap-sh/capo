"""Generated from Smithy shape ``com.amazonaws.s3tables#PutTableReplicationResponse``."""

from typing_extensions import TypedDict


class PutTableReplicationResponse(TypedDict, closed=True):
    version_token: "str"
    """<p>A new version token representing the updated replication configuration.</p>"""
    status: "str"
    """<p>The status of the replication configuration operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutTableReplicationResponse:
    out: PutTableReplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("versionToken") is not None:
        out["version_token"] = data["versionToken"]
    else:
        out["version_token"] = ""
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    return out
