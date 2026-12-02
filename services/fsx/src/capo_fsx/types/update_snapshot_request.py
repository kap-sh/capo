"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateSnapshotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.snapshot_id
    import capo_fsx.types.snapshot_name
    import capo_fsx.types.update_ontap_snapshot_configuration


class UpdateSnapshotRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    name: NotRequired["capo_fsx.types.snapshot_name.SnapshotName"]
    """<p>The name of the snapshot to update.</p>"""
    snapshot_id: NotRequired["capo_fsx.types.snapshot_id.SnapshotId"]
    """<p>The ID of the snapshot that you want to update, in the format <code>fsvolsnap-0123456789abcdef0</code>.</p>"""
    ontap_configuration: NotRequired[
        "capo_fsx.types.update_ontap_snapshot_configuration.UpdateOntapSnapshotConfiguration"
    ]
    """<p>The configuration of the ONTAP snapshot that you are updating.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSnapshotRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "name" in value:
        out["Name"] = value["name"]
    if "snapshot_id" in value:
        out["SnapshotId"] = value["snapshot_id"]
    if "ontap_configuration" in value:
        import capo_fsx.types.update_ontap_snapshot_configuration

        out["OntapConfiguration"] = (
            capo_fsx.types.update_ontap_snapshot_configuration.serialize_aws_json_1_1(
                value["ontap_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSnapshotRequest:
    out: UpdateSnapshotRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("SnapshotId") is not None:
        out["snapshot_id"] = data["SnapshotId"]
    if data.get("OntapConfiguration") is not None:
        import capo_fsx.types.update_ontap_snapshot_configuration

        out["ontap_configuration"] = (
            capo_fsx.types.update_ontap_snapshot_configuration.deserialize_aws_json_1_1(
                data["OntapConfiguration"]
            )
        )
    return out
