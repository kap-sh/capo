"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateVolumeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.update_ontap_volume_configuration
    import capo_fsx.types.update_open_zfs_volume_configuration
    import capo_fsx.types.volume_id
    import capo_fsx.types.volume_name


class UpdateVolumeRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    volume_id: NotRequired["capo_fsx.types.volume_id.VolumeId"]
    """<p>The ID of the volume that you want to update, in the format <code>fsvol-0123456789abcdef0</code>.</p>"""
    ontap_configuration: NotRequired[
        "capo_fsx.types.update_ontap_volume_configuration.UpdateOntapVolumeConfiguration"
    ]
    """<p>The configuration of the ONTAP volume that you are updating.</p>"""
    name: NotRequired["capo_fsx.types.volume_name.VolumeName"]
    """<p>The name of the OpenZFS volume. OpenZFS root volumes are automatically named <code>FSX</code>. Child volume names must be unique among their parent volume's children. The name of the volume is part of the mount string for the OpenZFS volume. </p>"""
    open_zfs_configuration: NotRequired[
        "capo_fsx.types.update_open_zfs_volume_configuration.UpdateOpenZFSVolumeConfiguration"
    ]
    """<p>The configuration of the OpenZFS volume that you are updating.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateVolumeRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "volume_id" in value:
        out["VolumeId"] = value["volume_id"]
    if "ontap_configuration" in value:
        import capo_fsx.types.update_ontap_volume_configuration

        out["OntapConfiguration"] = (
            capo_fsx.types.update_ontap_volume_configuration._serialize_aws_json_1_1(
                value["ontap_configuration"]
            )
        )
    if "name" in value:
        out["Name"] = value["name"]
    if "open_zfs_configuration" in value:
        import capo_fsx.types.update_open_zfs_volume_configuration

        out["OpenZFSConfiguration"] = (
            capo_fsx.types.update_open_zfs_volume_configuration._serialize_aws_json_1_1(
                value["open_zfs_configuration"]
            )
        )
    return out
