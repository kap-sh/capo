"""Generated from Smithy shape ``com.amazonaws.greengrass#ResourceDownloadOwnerSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.permission


class ResourceDownloadOwnerSetting(TypedDict, closed=True):
    group_owner: NotRequired["capo_greengrass.types.__string.__string"]
    """The group owner of the resource. This is the name of an existing Linux OS group on the system or a GID. The group's permissions are added to the Lambda process."""
    group_permission: NotRequired["capo_greengrass.types.permission.Permission"]
    """The permissions that the group owner has to the resource. Valid values are ''rw'' (read/write) or ''ro'' (read-only)."""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceDownloadOwnerSetting) -> dict:
    out: dict = {}
    if "group_owner" in value:
        out["GroupOwner"] = value["group_owner"]
    if "group_permission" in value:
        import capo_greengrass.types.permission

        out["GroupPermission"] = capo_greengrass.types.permission._serialize_json(
            value["group_permission"]
        )
    return out


def _deserialize_json(data: dict) -> ResourceDownloadOwnerSetting:
    out: ResourceDownloadOwnerSetting = {}  # type: ignore[typeddict-item]
    if data.get("GroupOwner") is not None:
        out["group_owner"] = data["GroupOwner"]
    if data.get("GroupPermission") is not None:
        import capo_greengrass.types.permission

        out["group_permission"] = capo_greengrass.types.permission._deserialize_json(
            data["GroupPermission"]
        )
    return out
