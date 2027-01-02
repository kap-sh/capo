"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#VersionControlInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.string
    import capo_migrationhubstrategy.types.version_control_type


class VersionControlInfo(TypedDict, closed=True):
    version_control_type: NotRequired[
        "capo_migrationhubstrategy.types.version_control_type.VersionControlType"
    ]
    """<p>The type of version control.</p>"""
    version_control_configuration_time_stamp: NotRequired[
        "capo_migrationhubstrategy.types.string.String"
    ]
    """<p>The time when the version control system was last configured.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VersionControlInfo:
    out: VersionControlInfo = {}  # type: ignore[typeddict-item]
    if data.get("versionControlType") is not None:
        out["version_control_type"] = data["versionControlType"]
    if data.get("versionControlConfigurationTimeStamp") is not None:
        out["version_control_configuration_time_stamp"] = data[
            "versionControlConfigurationTimeStamp"
        ]
    return out
