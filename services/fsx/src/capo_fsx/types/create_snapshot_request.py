"""Generated from Smithy shape ``com.amazonaws.fsx#CreateSnapshotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.create_ontap_snapshot_configuration
    import capo_fsx.types.snapshot_name
    import capo_fsx.types.tags
    import capo_fsx.types.volume_id


class CreateSnapshotRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    name: NotRequired["capo_fsx.types.snapshot_name.SnapshotName"]
    """<p>The name of the snapshot. </p>"""
    volume_id: NotRequired["capo_fsx.types.volume_id.VolumeId"]
    """<p>The ID of the volume that you are taking a snapshot of.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]
    ontap_configuration: NotRequired[
        "capo_fsx.types.create_ontap_snapshot_configuration.CreateOntapSnapshotConfiguration"
    ]
    """<p>Specifies the configuration to use when creating the ONTAP snapshot.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateSnapshotRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "name" in value:
        out["Name"] = value["name"]
    if "volume_id" in value:
        out["VolumeId"] = value["volume_id"]
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags.serialize_aws_json_1_1(value["tags"])
    if "ontap_configuration" in value:
        import capo_fsx.types.create_ontap_snapshot_configuration

        out["OntapConfiguration"] = (
            capo_fsx.types.create_ontap_snapshot_configuration.serialize_aws_json_1_1(
                value["ontap_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateSnapshotRequest:
    out: CreateSnapshotRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("VolumeId") is not None:
        out["volume_id"] = data["VolumeId"]
    if data.get("Tags") is not None:
        import capo_fsx.types.tags

        out["tags"] = capo_fsx.types.tags.deserialize_aws_json_1_1(data["Tags"])
    if data.get("OntapConfiguration") is not None:
        import capo_fsx.types.create_ontap_snapshot_configuration

        out["ontap_configuration"] = (
            capo_fsx.types.create_ontap_snapshot_configuration.deserialize_aws_json_1_1(
                data["OntapConfiguration"]
            )
        )
    return out
