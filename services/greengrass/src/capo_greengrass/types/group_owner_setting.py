"""Generated from Smithy shape ``com.amazonaws.greengrass#GroupOwnerSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__boolean
    import capo_greengrass.types.__string


class GroupOwnerSetting(TypedDict, closed=True):
    auto_add_group_owner: NotRequired["capo_greengrass.types.__boolean.__boolean"]
    """If true, AWS IoT Greengrass automatically adds the specified Linux OS group owner of the resource to the Lambda process privileges. Thus the Lambda process will have the file access permissions of the added Linux group."""
    group_owner: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the Linux OS group whose privileges will be added to the Lambda process. This field is optional."""


# --- restJson1 ser/de ---
def _serialize_json(value: GroupOwnerSetting) -> dict:
    out: dict = {}
    if "auto_add_group_owner" in value:
        out["AutoAddGroupOwner"] = value["auto_add_group_owner"]
    if "group_owner" in value:
        out["GroupOwner"] = value["group_owner"]
    return out


def _deserialize_json(data: dict) -> GroupOwnerSetting:
    out: GroupOwnerSetting = {}  # type: ignore[typeddict-item]
    if data.get("AutoAddGroupOwner") is not None:
        out["auto_add_group_owner"] = data["AutoAddGroupOwner"]
    if data.get("GroupOwner") is not None:
        out["group_owner"] = data["GroupOwner"]
    return out
