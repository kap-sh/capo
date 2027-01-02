"""Generated from Smithy shape ``com.amazonaws.fsx#CreateVolumeFromBackupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.backup_id
    import capo_fsx.types.client_request_token
    import capo_fsx.types.create_ontap_volume_configuration
    import capo_fsx.types.tags
    import capo_fsx.types.volume_name


class CreateVolumeFromBackupRequest(TypedDict, closed=True):
    backup_id: NotRequired["capo_fsx.types.backup_id.BackupId"]
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    name: NotRequired["capo_fsx.types.volume_name.VolumeName"]
    """<p>The name of the new volume you're creating.</p>"""
    ontap_configuration: NotRequired[
        "capo_fsx.types.create_ontap_volume_configuration.CreateOntapVolumeConfiguration"
    ]
    """<p>Specifies the configuration of the ONTAP volume that you are creating.</p>"""
    tags: NotRequired["capo_fsx.types.tags.Tags"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateVolumeFromBackupRequest) -> dict:
    out: dict = {}
    if "backup_id" in value:
        out["BackupId"] = value["backup_id"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "name" in value:
        out["Name"] = value["name"]
    if "ontap_configuration" in value:
        import capo_fsx.types.create_ontap_volume_configuration

        out["OntapConfiguration"] = (
            capo_fsx.types.create_ontap_volume_configuration._serialize_aws_json_1_1(
                value["ontap_configuration"]
            )
        )
    if "tags" in value:
        import capo_fsx.types.tags

        out["Tags"] = capo_fsx.types.tags._serialize_aws_json_1_1(value["tags"])
    return out
