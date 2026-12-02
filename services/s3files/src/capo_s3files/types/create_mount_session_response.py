"""Generated from Smithy shape ``com.amazonaws.s3files#CreateMountSessionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3files.types.availability_zone_id
    import capo_s3files.types.file_system_id
    import capo_s3files.types.mount_session_endpoints


class CreateMountSessionResponse(TypedDict, closed=True):
    file_system_id: NotRequired["capo_s3files.types.file_system_id.FileSystemId"]
    """<p>The ID of the S3 File System that the mount session applies to.</p>"""
    preferred_availability_zone_id: NotRequired[
        "capo_s3files.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the preferred Availability Zone that was specified in the request, if any. The Availability Zone of an individual endpoint can differ from this value.</p>"""
    endpoints: NotRequired[
        "capo_s3files.types.mount_session_endpoints.MountSessionEndpoints"
    ]
    """<p>The endpoints that you can use to mount the file system. Each endpoint includes an IP address, a port, and a mount token.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateMountSessionResponse) -> dict:
    out: dict = {}
    if "file_system_id" in value:
        out["fileSystemId"] = value["file_system_id"]
    if "preferred_availability_zone_id" in value:
        out["preferredAvailabilityZoneId"] = value["preferred_availability_zone_id"]
    if "endpoints" in value:
        import capo_s3files.types.mount_session_endpoints

        out["endpoints"] = capo_s3files.types.mount_session_endpoints.serialize_json(
            value["endpoints"]
        )
    return out


def deserialize_json(data: dict) -> CreateMountSessionResponse:
    out: CreateMountSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("fileSystemId") is not None:
        out["file_system_id"] = data["fileSystemId"]
    if data.get("preferredAvailabilityZoneId") is not None:
        out["preferred_availability_zone_id"] = data["preferredAvailabilityZoneId"]
    if data.get("endpoints") is not None:
        import capo_s3files.types.mount_session_endpoints

        out["endpoints"] = capo_s3files.types.mount_session_endpoints.deserialize_json(
            data["endpoints"]
        )
    return out


def redact_sensitive(value: CreateMountSessionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "endpoints" in value:
        import capo_s3files.types.mount_session_endpoints

        out["endpoints"] = capo_s3files.types.mount_session_endpoints.redact_sensitive(
            value["endpoints"]
        )
    return out
