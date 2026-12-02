"""Generated from Smithy shape ``com.amazonaws.cloudextensions#GroupSetting``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability_list
    import capo_cloudextensions.types.setting_list


class GroupSetting(TypedDict, closed=True):
    settings: "capo_cloudextensions.types.setting_list.SettingList"
    """The settings within this group."""
    capabilities: NotRequired[
        "capo_cloudextensions.types.capability_list.CapabilityList"
    ]
    """Optional capabilities scoped to this group."""


# --- restJson1 ser/de ---
def serialize_json(value: GroupSetting) -> dict:
    out: dict = {}
    import capo_cloudextensions.types.setting_list

    out["settings"] = capo_cloudextensions.types.setting_list.serialize_json(
        value["settings"]
    )
    if "capabilities" in value:
        import capo_cloudextensions.types.capability_list

        out["capabilities"] = capo_cloudextensions.types.capability_list.serialize_json(
            value["capabilities"]
        )
    return out


def deserialize_json(data: dict) -> GroupSetting:
    out: GroupSetting = {}  # type: ignore[typeddict-item]
    if data.get("settings") is not None:
        import capo_cloudextensions.types.setting_list

        out["settings"] = capo_cloudextensions.types.setting_list.deserialize_json(
            data["settings"]
        )
    else:
        out["settings"] = []
    if data.get("capabilities") is not None:
        import capo_cloudextensions.types.capability_list

        out["capabilities"] = (
            capo_cloudextensions.types.capability_list.deserialize_json(
                data["capabilities"]
            )
        )
    return out
