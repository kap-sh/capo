"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ExtensionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.capability_list
    import capo_cloudextensions.types.interface_list
    import capo_cloudextensions.types.setting_list


class ExtensionConfiguration(TypedDict, closed=True):
    settings: NotRequired["capo_cloudextensions.types.setting_list.SettingList"]
    """The configurable settings exposed by this extension."""
    capabilities: NotRequired[
        "capo_cloudextensions.types.capability_list.CapabilityList"
    ]
    """The host capabilities this extension requires to function (filesystem access, AWS service calls, exec permissions)."""
    interfaces: NotRequired["capo_cloudextensions.types.interface_list.InterfaceList"]
    """The interfaces this extension serves to clients."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExtensionConfiguration:
    out: ExtensionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("settings") is not None:
        import capo_cloudextensions.types.setting_list

        out["settings"] = capo_cloudextensions.types.setting_list._deserialize_json(
            data["settings"]
        )
    if data.get("capabilities") is not None:
        import capo_cloudextensions.types.capability_list

        out["capabilities"] = (
            capo_cloudextensions.types.capability_list._deserialize_json(
                data["capabilities"]
            )
        )
    if data.get("interfaces") is not None:
        import capo_cloudextensions.types.interface_list

        out["interfaces"] = capo_cloudextensions.types.interface_list._deserialize_json(
            data["interfaces"]
        )
    return out
