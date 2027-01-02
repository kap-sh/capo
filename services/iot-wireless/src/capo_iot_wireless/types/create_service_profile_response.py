"""Generated from Smithy shape ``com.amazonaws.iotwireless#CreateServiceProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.service_profile_arn
    import capo_iot_wireless.types.service_profile_id


class CreateServiceProfileResponse(TypedDict, closed=True):
    arn: NotRequired["capo_iot_wireless.types.service_profile_arn.ServiceProfileArn"]
    """<p>The Amazon Resource Name of the new resource.</p>"""
    id: NotRequired["capo_iot_wireless.types.service_profile_id.ServiceProfileId"]
    """<p>The ID of the new service profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateServiceProfileResponse:
    out: CreateServiceProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
