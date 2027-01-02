"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteSnapshotRequest``."""

from typing_extensions import TypedDict


class DeleteSnapshotRequest(TypedDict, closed=True):
    snapshot_name: "str"
    """<p>The name of the snapshot to be deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSnapshotRequest) -> dict:
    out: dict = {}
    out["snapshotName"] = value["snapshot_name"]
    return out
