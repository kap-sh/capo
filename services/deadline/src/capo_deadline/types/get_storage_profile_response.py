"""Generated from Smithy shape ``com.amazonaws.deadline#GetStorageProfileResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.created_at
    import capo_deadline.types.created_by
    import capo_deadline.types.file_system_locations_list
    import capo_deadline.types.resource_name
    import capo_deadline.types.storage_profile_id
    import capo_deadline.types.storage_profile_operating_system_family
    import capo_deadline.types.updated_at
    import capo_deadline.types.updated_by


class GetStorageProfileResponse(TypedDict, closed=True):
    storage_profile_id: "capo_deadline.types.storage_profile_id.StorageProfileId"
    """The storage profile ID."""
    display_name: "capo_deadline.types.resource_name.ResourceName"
    """<p>The display name of the storage profile.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    os_family: "capo_deadline.types.storage_profile_operating_system_family.StorageProfileOperatingSystemFamily"
    """The operating system (OS) for the storage profile."""
    created_at: "capo_deadline.types.created_at.CreatedAt"
    """The date and time the resource was created."""
    created_by: "capo_deadline.types.created_by.CreatedBy"
    """The user or system that created this resource."""
    updated_at: NotRequired["capo_deadline.types.updated_at.UpdatedAt"]
    """The date and time the resource was updated."""
    updated_by: NotRequired["capo_deadline.types.updated_by.UpdatedBy"]
    """The user or system that updated this resource."""
    file_system_locations: NotRequired[
        "capo_deadline.types.file_system_locations_list.FileSystemLocationsList"
    ]
    """The location of the files for the storage profile."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetStorageProfileResponse:
    out: GetStorageProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("storageProfileId") is not None:
        out["storage_profile_id"] = data["storageProfileId"]
    else:
        out["storage_profile_id"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("osFamily") is not None:
        import capo_deadline.types.storage_profile_operating_system_family

        out["os_family"] = (
            capo_deadline.types.storage_profile_operating_system_family._deserialize_json(
                data["osFamily"]
            )
        )
    else:
        import typing

        out["os_family"] = typing.cast(
            "capo_deadline.types.storage_profile_operating_system_family.StorageProfileOperatingSystemFamily",
            "",
        )
    if data.get("createdAt") is not None:
        import capo_deadline.types.created_at

        out["created_at"] = capo_deadline.types.created_at._deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    else:
        out["created_by"] = ""
    if data.get("updatedAt") is not None:
        import capo_deadline.types.updated_at

        out["updated_at"] = capo_deadline.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    if data.get("fileSystemLocations") is not None:
        import capo_deadline.types.file_system_locations_list

        out["file_system_locations"] = (
            capo_deadline.types.file_system_locations_list._deserialize_json(
                data["fileSystemLocations"]
            )
        )
    return out


def _redact_sensitive(value: GetStorageProfileResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "file_system_locations" in value:
        import capo_deadline.types.file_system_locations_list

        out["file_system_locations"] = (
            capo_deadline.types.file_system_locations_list._redact_sensitive(
                value["file_system_locations"]
            )
        )
    return out
