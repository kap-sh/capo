"""Generated from Smithy shape ``com.amazonaws.deadline#GetStorageProfileForQueueResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.file_system_locations_list
    import capo_deadline.types.resource_name
    import capo_deadline.types.storage_profile_id
    import capo_deadline.types.storage_profile_operating_system_family


class GetStorageProfileForQueueResponse(TypedDict, closed=True):
    storage_profile_id: "capo_deadline.types.storage_profile_id.StorageProfileId"
    """The storage profile ID."""
    display_name: "capo_deadline.types.resource_name.ResourceName"
    """<p>The display name of the storage profile connected to a queue.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    os_family: "capo_deadline.types.storage_profile_operating_system_family.StorageProfileOperatingSystemFamily"
    """The operating system of the storage profile in the queue."""
    file_system_locations: NotRequired[
        "capo_deadline.types.file_system_locations_list.FileSystemLocationsList"
    ]
    """The location of the files for the storage profile within the queue."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetStorageProfileForQueueResponse:
    out: GetStorageProfileForQueueResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("fileSystemLocations") is not None:
        import capo_deadline.types.file_system_locations_list

        out["file_system_locations"] = (
            capo_deadline.types.file_system_locations_list._deserialize_json(
                data["fileSystemLocations"]
            )
        )
    return out


def _redact_sensitive(value: GetStorageProfileForQueueResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "file_system_locations" in value:
        import capo_deadline.types.file_system_locations_list

        out["file_system_locations"] = (
            capo_deadline.types.file_system_locations_list._redact_sensitive(
                value["file_system_locations"]
            )
        )
    return out
