"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#LocalTimeZoneConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.local_time_zone_detection
    import capo_connectcampaignsv2.types.local_time_zone_detection_scope
    import capo_connectcampaignsv2.types.time_zone


class LocalTimeZoneConfig(TypedDict, closed=True):
    default_time_zone: NotRequired["capo_connectcampaignsv2.types.time_zone.TimeZone"]
    local_time_zone_detection: NotRequired[
        "capo_connectcampaignsv2.types.local_time_zone_detection.LocalTimeZoneDetection"
    ]
    local_time_zone_detection_scope: NotRequired[
        "capo_connectcampaignsv2.types.local_time_zone_detection_scope.LocalTimeZoneDetectionScope"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: LocalTimeZoneConfig) -> dict:
    out: dict = {}
    if "default_time_zone" in value:
        out["defaultTimeZone"] = value["default_time_zone"]
    if "local_time_zone_detection" in value:
        import capo_connectcampaignsv2.types.local_time_zone_detection

        out["localTimeZoneDetection"] = (
            capo_connectcampaignsv2.types.local_time_zone_detection._serialize_json(
                value["local_time_zone_detection"]
            )
        )
    if "local_time_zone_detection_scope" in value:
        out["localTimeZoneDetectionScope"] = value["local_time_zone_detection_scope"]
    return out


def _deserialize_json(data: dict) -> LocalTimeZoneConfig:
    out: LocalTimeZoneConfig = {}  # type: ignore[typeddict-item]
    if data.get("defaultTimeZone") is not None:
        out["default_time_zone"] = data["defaultTimeZone"]
    if data.get("localTimeZoneDetection") is not None:
        import capo_connectcampaignsv2.types.local_time_zone_detection

        out["local_time_zone_detection"] = (
            capo_connectcampaignsv2.types.local_time_zone_detection._deserialize_json(
                data["localTimeZoneDetection"]
            )
        )
    if data.get("localTimeZoneDetectionScope") is not None:
        out["local_time_zone_detection_scope"] = data["localTimeZoneDetectionScope"]
    return out
