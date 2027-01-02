"""Generated from Smithy shape ``com.amazonaws.iotwireless#ImportedSidewalkDevice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.last_update_time
    import capo_iot_wireless.types.onboard_status
    import capo_iot_wireless.types.onboard_status_reason
    import capo_iot_wireless.types.sidewalk_manufacturing_sn


class ImportedSidewalkDevice(TypedDict, closed=True):
    sidewalk_manufacturing_sn: NotRequired[
        "capo_iot_wireless.types.sidewalk_manufacturing_sn.SidewalkManufacturingSn"
    ]
    """<p>The Sidewalk manufacturing serial number (SMSN) of the Sidewalk device.</p>"""
    onboarding_status: NotRequired[
        "capo_iot_wireless.types.onboard_status.OnboardStatus"
    ]
    """<p>The onboarding status of the Sidewalk device in the import task.</p>"""
    onboarding_status_reason: NotRequired[
        "capo_iot_wireless.types.onboard_status_reason.OnboardStatusReason"
    ]
    """<p>The reason for the onboarding status information for the Sidewalk device.</p>"""
    last_update_time: NotRequired[
        "capo_iot_wireless.types.last_update_time.LastUpdateTime"
    ]
    """<p>The time at which the status information was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportedSidewalkDevice:
    out: ImportedSidewalkDevice = {}  # type: ignore[typeddict-item]
    if data.get("SidewalkManufacturingSn") is not None:
        out["sidewalk_manufacturing_sn"] = data["SidewalkManufacturingSn"]
    if data.get("OnboardingStatus") is not None:
        import capo_iot_wireless.types.onboard_status

        out["onboarding_status"] = (
            capo_iot_wireless.types.onboard_status._deserialize_json(
                data["OnboardingStatus"]
            )
        )
    if data.get("OnboardingStatusReason") is not None:
        out["onboarding_status_reason"] = data["OnboardingStatusReason"]
    if data.get("LastUpdateTime") is not None:
        import capo_iot_wireless.types.last_update_time

        out["last_update_time"] = (
            capo_iot_wireless.types.last_update_time._deserialize_json(
                data["LastUpdateTime"]
            )
        )
    return out
