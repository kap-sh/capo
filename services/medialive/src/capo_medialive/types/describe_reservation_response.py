"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeReservationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__double
    import capo_medialive.types.__integer
    import capo_medialive.types.__string
    import capo_medialive.types.offering_duration_units
    import capo_medialive.types.offering_type
    import capo_medialive.types.renewal_settings
    import capo_medialive.types.reservation_resource_specification
    import capo_medialive.types.reservation_state
    import capo_medialive.types.tags


class DescribeReservationResponse(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """Unique reservation ARN, e.g. 'arn:aws:medialive:us-west-2:123456789012:reservation:1234567'"""
    count: NotRequired["capo_medialive.types.__integer.__integer"]
    """Number of reserved resources"""
    currency_code: NotRequired["capo_medialive.types.__string.__string"]
    """Currency code for usagePrice and fixedPrice in ISO-4217 format, e.g. 'USD'"""
    duration: NotRequired["capo_medialive.types.__integer.__integer"]
    """Lease duration, e.g. '12'"""
    duration_units: NotRequired[
        "capo_medialive.types.offering_duration_units.OfferingDurationUnits"
    ]
    """Units for duration, e.g. 'MONTHS'"""
    end: NotRequired["capo_medialive.types.__string.__string"]
    """Reservation UTC end date and time in ISO-8601 format, e.g. '2019-03-01T00:00:00'"""
    fixed_price: NotRequired["capo_medialive.types.__double.__double"]
    """One-time charge for each reserved resource, e.g. '0.0' for a NO_UPFRONT offering"""
    name: NotRequired["capo_medialive.types.__string.__string"]
    """User specified reservation name"""
    offering_description: NotRequired["capo_medialive.types.__string.__string"]
    """Offering description, e.g. 'HD AVC output at 10-20 Mbps, 30 fps, and standard VQ in US West (Oregon)'"""
    offering_id: NotRequired["capo_medialive.types.__string.__string"]
    """Unique offering ID, e.g. '87654321'"""
    offering_type: NotRequired["capo_medialive.types.offering_type.OfferingType"]
    """Offering type, e.g. 'NO_UPFRONT'"""
    region: NotRequired["capo_medialive.types.__string.__string"]
    """AWS region, e.g. 'us-west-2'"""
    renewal_settings: NotRequired[
        "capo_medialive.types.renewal_settings.RenewalSettings"
    ]
    """Renewal settings for the reservation"""
    reservation_id: NotRequired["capo_medialive.types.__string.__string"]
    """Unique reservation ID, e.g. '1234567'"""
    resource_specification: NotRequired[
        "capo_medialive.types.reservation_resource_specification.ReservationResourceSpecification"
    ]
    """Resource configuration details"""
    start: NotRequired["capo_medialive.types.__string.__string"]
    """Reservation UTC start date and time in ISO-8601 format, e.g. '2018-03-01T00:00:00'"""
    state: NotRequired["capo_medialive.types.reservation_state.ReservationState"]
    """Current state of reservation, e.g. 'ACTIVE'"""
    tags: NotRequired["capo_medialive.types.tags.Tags"]
    """A collection of key-value pairs"""
    usage_price: NotRequired["capo_medialive.types.__double.__double"]
    """Recurring usage charge for each reserved resource, e.g. '157.0'"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeReservationResponse:
    out: DescribeReservationResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("duration") is not None:
        out["duration"] = data["duration"]
    if data.get("durationUnits") is not None:
        import capo_medialive.types.offering_duration_units

        out["duration_units"] = (
            capo_medialive.types.offering_duration_units._deserialize_json(
                data["durationUnits"]
            )
        )
    if data.get("end") is not None:
        out["end"] = data["end"]
    if data.get("fixedPrice") is not None:
        out["fixed_price"] = float(data["fixedPrice"])
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("offeringDescription") is not None:
        out["offering_description"] = data["offeringDescription"]
    if data.get("offeringId") is not None:
        out["offering_id"] = data["offeringId"]
    if data.get("offeringType") is not None:
        import capo_medialive.types.offering_type

        out["offering_type"] = capo_medialive.types.offering_type._deserialize_json(
            data["offeringType"]
        )
    if data.get("region") is not None:
        out["region"] = data["region"]
    if data.get("renewalSettings") is not None:
        import capo_medialive.types.renewal_settings

        out["renewal_settings"] = (
            capo_medialive.types.renewal_settings._deserialize_json(
                data["renewalSettings"]
            )
        )
    if data.get("reservationId") is not None:
        out["reservation_id"] = data["reservationId"]
    if data.get("resourceSpecification") is not None:
        import capo_medialive.types.reservation_resource_specification

        out["resource_specification"] = (
            capo_medialive.types.reservation_resource_specification._deserialize_json(
                data["resourceSpecification"]
            )
        )
    if data.get("start") is not None:
        out["start"] = data["start"]
    if data.get("state") is not None:
        import capo_medialive.types.reservation_state

        out["state"] = capo_medialive.types.reservation_state._deserialize_json(
            data["state"]
        )
    if data.get("tags") is not None:
        import capo_medialive.types.tags

        out["tags"] = capo_medialive.types.tags._deserialize_json(data["tags"])
    if data.get("usagePrice") is not None:
        out["usage_price"] = float(data["usagePrice"])
    return out
