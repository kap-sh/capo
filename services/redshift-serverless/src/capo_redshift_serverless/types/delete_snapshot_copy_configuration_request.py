"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#DeleteSnapshotCopyConfigurationRequest``."""

from typing_extensions import TypedDict


class DeleteSnapshotCopyConfigurationRequest(TypedDict, closed=True):
    snapshot_copy_configuration_id: "str"
    """<p>The ID of the snapshot copy configuration to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSnapshotCopyConfigurationRequest) -> dict:
    out: dict = {}
    out["snapshotCopyConfigurationId"] = value["snapshot_copy_configuration_id"]
    return out
