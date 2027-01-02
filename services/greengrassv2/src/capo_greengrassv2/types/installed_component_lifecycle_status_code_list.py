"""Generated from Smithy shape ``com.amazonaws.greengrassv2#InstalledComponentLifecycleStatusCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.installed_component_lifecycle_status_code

InstalledComponentLifecycleStatusCodeList: TypeAlias = list[
    "capo_greengrassv2.types.installed_component_lifecycle_status_code.InstalledComponentLifecycleStatusCode"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstalledComponentLifecycleStatusCodeList:
    return [item for item in data if item is not None]
