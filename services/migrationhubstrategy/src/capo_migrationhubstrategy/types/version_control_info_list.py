"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#VersionControlInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.version_control_info

VersionControlInfoList: TypeAlias = list[
    "capo_migrationhubstrategy.types.version_control_info.VersionControlInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VersionControlInfoList:
    import capo_migrationhubstrategy.types.version_control_info

    out: VersionControlInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhubstrategy.types.version_control_info._deserialize_json(item)
        )
    return out
