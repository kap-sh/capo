"""Generated from Smithy shape ``com.amazonaws.medialive#Scte35DeliveryRestrictions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.scte35_archive_allowed_flag
    import capo_medialive.types.scte35_device_restrictions
    import capo_medialive.types.scte35_no_regional_blackout_flag
    import capo_medialive.types.scte35_web_delivery_allowed_flag


class Scte35DeliveryRestrictions(TypedDict, closed=True):
    archive_allowed_flag: NotRequired[
        "capo_medialive.types.scte35_archive_allowed_flag.Scte35ArchiveAllowedFlag"
    ]
    """Corresponds to SCTE-35 archive_allowed_flag."""
    device_restrictions: NotRequired[
        "capo_medialive.types.scte35_device_restrictions.Scte35DeviceRestrictions"
    ]
    """Corresponds to SCTE-35 device_restrictions parameter."""
    no_regional_blackout_flag: NotRequired[
        "capo_medialive.types.scte35_no_regional_blackout_flag.Scte35NoRegionalBlackoutFlag"
    ]
    """Corresponds to SCTE-35 no_regional_blackout_flag parameter."""
    web_delivery_allowed_flag: NotRequired[
        "capo_medialive.types.scte35_web_delivery_allowed_flag.Scte35WebDeliveryAllowedFlag"
    ]
    """Corresponds to SCTE-35 web_delivery_allowed_flag parameter."""


# --- restJson1 ser/de ---
def _serialize_json(value: Scte35DeliveryRestrictions) -> dict:
    out: dict = {}
    if "archive_allowed_flag" in value:
        import capo_medialive.types.scte35_archive_allowed_flag

        out["archiveAllowedFlag"] = (
            capo_medialive.types.scte35_archive_allowed_flag._serialize_json(
                value["archive_allowed_flag"]
            )
        )
    if "device_restrictions" in value:
        import capo_medialive.types.scte35_device_restrictions

        out["deviceRestrictions"] = (
            capo_medialive.types.scte35_device_restrictions._serialize_json(
                value["device_restrictions"]
            )
        )
    if "no_regional_blackout_flag" in value:
        import capo_medialive.types.scte35_no_regional_blackout_flag

        out["noRegionalBlackoutFlag"] = (
            capo_medialive.types.scte35_no_regional_blackout_flag._serialize_json(
                value["no_regional_blackout_flag"]
            )
        )
    if "web_delivery_allowed_flag" in value:
        import capo_medialive.types.scte35_web_delivery_allowed_flag

        out["webDeliveryAllowedFlag"] = (
            capo_medialive.types.scte35_web_delivery_allowed_flag._serialize_json(
                value["web_delivery_allowed_flag"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Scte35DeliveryRestrictions:
    out: Scte35DeliveryRestrictions = {}  # type: ignore[typeddict-item]
    if data.get("archiveAllowedFlag") is not None:
        import capo_medialive.types.scte35_archive_allowed_flag

        out["archive_allowed_flag"] = (
            capo_medialive.types.scte35_archive_allowed_flag._deserialize_json(
                data["archiveAllowedFlag"]
            )
        )
    if data.get("deviceRestrictions") is not None:
        import capo_medialive.types.scte35_device_restrictions

        out["device_restrictions"] = (
            capo_medialive.types.scte35_device_restrictions._deserialize_json(
                data["deviceRestrictions"]
            )
        )
    if data.get("noRegionalBlackoutFlag") is not None:
        import capo_medialive.types.scte35_no_regional_blackout_flag

        out["no_regional_blackout_flag"] = (
            capo_medialive.types.scte35_no_regional_blackout_flag._deserialize_json(
                data["noRegionalBlackoutFlag"]
            )
        )
    if data.get("webDeliveryAllowedFlag") is not None:
        import capo_medialive.types.scte35_web_delivery_allowed_flag

        out["web_delivery_allowed_flag"] = (
            capo_medialive.types.scte35_web_delivery_allowed_flag._deserialize_json(
                data["webDeliveryAllowedFlag"]
            )
        )
    return out
