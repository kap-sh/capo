"""Generated from Smithy shape ``com.amazonaws.medialive#Esam``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min_negative1000_max1000
    import capo_medialive.types.__string
    import capo_medialive.types.__string_max256
    import capo_medialive.types.__string_max2048


class Esam(TypedDict, closed=True):
    acquisition_point_id: NotRequired[
        "capo_medialive.types.__string_max256.__stringMax256"
    ]
    """Sent as acquisitionPointIdentity to identify the MediaLive channel to the POIS."""
    ad_avail_offset: NotRequired[
        "capo_medialive.types.__integer_min_negative1000_max1000.__integerMinNegative1000Max1000"
    ]
    """When specified, this offset (in milliseconds) is added to the input Ad Avail PTS time. This only applies to embedded SCTE 104/35 messages and does not apply to OOB messages."""
    password_param: NotRequired["capo_medialive.types.__string.__string"]
    """Documentation update needed"""
    pois_endpoint: NotRequired["capo_medialive.types.__string_max2048.__stringMax2048"]
    """The URL of the signal conditioner endpoint on the Placement Opportunity Information System (POIS). MediaLive sends SignalProcessingEvents here when SCTE-35 messages are read."""
    username: NotRequired["capo_medialive.types.__string.__string"]
    """Documentation update needed"""
    zone_identity: NotRequired["capo_medialive.types.__string_max256.__stringMax256"]
    """Optional data sent as zoneIdentity to identify the MediaLive channel to the POIS."""


# --- restJson1 ser/de ---
def _serialize_json(value: Esam) -> dict:
    out: dict = {}
    if "acquisition_point_id" in value:
        out["acquisitionPointId"] = value["acquisition_point_id"]
    if "ad_avail_offset" in value:
        out["adAvailOffset"] = value["ad_avail_offset"]
    if "password_param" in value:
        out["passwordParam"] = value["password_param"]
    if "pois_endpoint" in value:
        out["poisEndpoint"] = value["pois_endpoint"]
    if "username" in value:
        out["username"] = value["username"]
    if "zone_identity" in value:
        out["zoneIdentity"] = value["zone_identity"]
    return out


def _deserialize_json(data: dict) -> Esam:
    out: Esam = {}  # type: ignore[typeddict-item]
    if data.get("acquisitionPointId") is not None:
        out["acquisition_point_id"] = data["acquisitionPointId"]
    if data.get("adAvailOffset") is not None:
        out["ad_avail_offset"] = data["adAvailOffset"]
    if data.get("passwordParam") is not None:
        out["password_param"] = data["passwordParam"]
    if data.get("poisEndpoint") is not None:
        out["pois_endpoint"] = data["poisEndpoint"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("zoneIdentity") is not None:
        out["zone_identity"] = data["zoneIdentity"]
    return out
