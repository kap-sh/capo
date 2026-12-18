"""Generated from Smithy shape ``com.amazonaws.efs#CreateMountSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.availability_zone_id
    import capo_efs.types.file_system_id
    import capo_efs.types.network_origin


class CreateMountSessionRequest(TypedDict, closed=True):
    file_system_id: "capo_efs.types.file_system_id.FileSystemId"
    """<p>The ID of the file system for which to create the mount session.</p>"""
    preferred_availability_zone_id: NotRequired[
        "capo_efs.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone (for example, <code>use1-az1</code>) in which you prefer the returned endpoints to be located. The Availability Zone must be in the same Amazon Web Services Region as the file system. This preference is best effort: if Amazon EFS can't provide an endpoint in the preferred Availability Zone, it returns endpoints in another Availability Zone instead of failing the request. If you don't specify a value, Amazon EFS returns endpoints without an Availability Zone preference.</p>"""
    network_origin: NotRequired["capo_efs.types.network_origin.NetworkOrigin"]
    """<p>Indicates whether the client connects to the file system from within the Amazon Web Services Cloud (<code>AWS_NETWORK</code>). External network (<code>EXTERNAL_NETWORK</code>) connections are not supported.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateMountSessionRequest) -> dict:
    out: dict = {}
    if "preferred_availability_zone_id" in value:
        out["PreferredAvailabilityZoneId"] = value["preferred_availability_zone_id"]
    if "network_origin" in value:
        import capo_efs.types.network_origin

        out["NetworkOrigin"] = capo_efs.types.network_origin.serialize_json(
            value["network_origin"]
        )
    return out


def deserialize_json(data: dict) -> CreateMountSessionRequest:
    out: CreateMountSessionRequest = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    else:
        out["file_system_id"] = ""
    if data.get("PreferredAvailabilityZoneId") is not None:
        out["preferred_availability_zone_id"] = data["PreferredAvailabilityZoneId"]
    if data.get("NetworkOrigin") is not None:
        import capo_efs.types.network_origin

        out["network_origin"] = capo_efs.types.network_origin.deserialize_json(
            data["NetworkOrigin"]
        )
    return out
