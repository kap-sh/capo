"""Generated from Smithy shape ``com.amazonaws.efs#CreateMountSessionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.availability_zone_id
    import capo_efs.types.file_system_id
    import capo_efs.types.mount_session_endpoints


class CreateMountSessionResponse(TypedDict, closed=True):
    file_system_id: NotRequired["capo_efs.types.file_system_id.FileSystemId"]
    """<p>The ID of the file system that the mount session applies to.</p>"""
    preferred_availability_zone_id: NotRequired[
        "capo_efs.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The ID of the preferred Availability Zone that was specified in the request, if any. The Availability Zone of an individual endpoint can differ from this value.</p>"""
    endpoints: NotRequired[
        "capo_efs.types.mount_session_endpoints.MountSessionEndpoints"
    ]
    """<p>The endpoints that you can use to mount the file system. Each endpoint includes an IP address, a port, and a mount token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateMountSessionResponse:
    out: CreateMountSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("FileSystemId") is not None:
        out["file_system_id"] = data["FileSystemId"]
    if data.get("PreferredAvailabilityZoneId") is not None:
        out["preferred_availability_zone_id"] = data["PreferredAvailabilityZoneId"]
    if data.get("Endpoints") is not None:
        import capo_efs.types.mount_session_endpoints

        out["endpoints"] = capo_efs.types.mount_session_endpoints._deserialize_json(
            data["Endpoints"]
        )
    return out


def _redact_sensitive(value: CreateMountSessionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "endpoints" in value:
        import capo_efs.types.mount_session_endpoints

        out["endpoints"] = capo_efs.types.mount_session_endpoints._redact_sensitive(
            value["endpoints"]
        )
    return out
