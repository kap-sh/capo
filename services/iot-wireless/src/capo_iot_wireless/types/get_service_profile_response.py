"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetServiceProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_get_service_profile_info
    import capo_iot_wireless.types.service_profile_arn
    import capo_iot_wireless.types.service_profile_id
    import capo_iot_wireless.types.service_profile_name


class GetServiceProfileResponse(TypedDict, closed=True):
    arn: NotRequired["capo_iot_wireless.types.service_profile_arn.ServiceProfileArn"]
    """<p>The Amazon Resource Name of the resource.</p>"""
    name: NotRequired["capo_iot_wireless.types.service_profile_name.ServiceProfileName"]
    """<p>The name of the resource.</p>"""
    id: NotRequired["capo_iot_wireless.types.service_profile_id.ServiceProfileId"]
    """<p>The ID of the service profile.</p>"""
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_get_service_profile_info.LoRaWANGetServiceProfileInfo"
    ]
    """<p>Information about the service profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetServiceProfileResponse:
    out: GetServiceProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_get_service_profile_info

        out["lo_ra_wan"] = (
            capo_iot_wireless.types.lo_ra_wan_get_service_profile_info._deserialize_json(
                data["LoRaWAN"]
            )
        )
    return out
