"""Generated from Smithy shape ``com.amazonaws.iotwireless#SidewalkGetStartImportInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.device_creation_file_list
    import capo_iot_wireless.types.role
    import capo_iot_wireless.types.sidewalk_positioning


class SidewalkGetStartImportInfo(TypedDict, closed=True):
    device_creation_file_list: NotRequired[
        "capo_iot_wireless.types.device_creation_file_list.DeviceCreationFileList"
    ]
    """<p>List of Sidewalk devices that are added to the import task.</p>"""
    role: NotRequired["capo_iot_wireless.types.role.Role"]
    """<p>The IAM role that allows AWS IoT Wireless to access the CSV file in the S3 bucket.</p>"""
    positioning: NotRequired[
        "capo_iot_wireless.types.sidewalk_positioning.SidewalkPositioning"
    ]
    """<p>The Positioning object of the Sidewalk device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SidewalkGetStartImportInfo:
    out: SidewalkGetStartImportInfo = {}  # type: ignore[typeddict-item]
    if data.get("DeviceCreationFileList") is not None:
        import capo_iot_wireless.types.device_creation_file_list

        out["device_creation_file_list"] = (
            capo_iot_wireless.types.device_creation_file_list._deserialize_json(
                data["DeviceCreationFileList"]
            )
        )
    if data.get("Role") is not None:
        out["role"] = data["Role"]
    if data.get("Positioning") is not None:
        import capo_iot_wireless.types.sidewalk_positioning

        out["positioning"] = (
            capo_iot_wireless.types.sidewalk_positioning._deserialize_json(
                data["Positioning"]
            )
        )
    return out
