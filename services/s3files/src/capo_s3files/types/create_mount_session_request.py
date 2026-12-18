"""Generated from Smithy shape ``com.amazonaws.s3files#CreateMountSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3files.types.availability_zone_id
    import capo_s3files.types.file_system_id
    import capo_s3files.types.network_origin


class CreateMountSessionRequest(TypedDict, closed=True):
    file_system_id: "capo_s3files.types.file_system_id.FileSystemId"
    """<p>The ID of the S3 File System for which to create the mount session.</p>"""
    preferred_availability_zone_id: NotRequired[
        "capo_s3files.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone (for example, <code>use1-az1</code>) in which you prefer the returned endpoints to be located. The Availability Zone must be in the same Amazon Web Services Region as the file system. This preference is best effort: if an endpoint in the preferred Availability Zone isn't available, endpoints in another Availability Zone are returned instead of failing the request. If you don't specify a value, endpoints are returned without an Availability Zone preference.</p>"""
    network_origin: NotRequired["capo_s3files.types.network_origin.NetworkOrigin"]
    """<p>Indicates whether the client connects to the file system from within the Amazon Web Services Cloud (<code>AWS_NETWORK</code>). External network (<code>EXTERNAL_NETWORK</code>) connections are not supported.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateMountSessionRequest) -> dict:
    out: dict = {}
    if "preferred_availability_zone_id" in value:
        out["preferredAvailabilityZoneId"] = value["preferred_availability_zone_id"]
    if "network_origin" in value:
        import capo_s3files.types.network_origin

        out["networkOrigin"] = capo_s3files.types.network_origin.serialize_json(
            value["network_origin"]
        )
    return out


def deserialize_json(data: dict) -> CreateMountSessionRequest:
    out: CreateMountSessionRequest = {}  # type: ignore[typeddict-item]
    if data.get("fileSystemId") is not None:
        out["file_system_id"] = data["fileSystemId"]
    else:
        out["file_system_id"] = ""
    if data.get("preferredAvailabilityZoneId") is not None:
        out["preferred_availability_zone_id"] = data["preferredAvailabilityZoneId"]
    if data.get("networkOrigin") is not None:
        import capo_s3files.types.network_origin

        out["network_origin"] = capo_s3files.types.network_origin.deserialize_json(
            data["networkOrigin"]
        )
    return out
