"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeOfferingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__double
    import capo_medialive.types.__integer
    import capo_medialive.types.__string
    import capo_medialive.types.offering_duration_units
    import capo_medialive.types.offering_type
    import capo_medialive.types.reservation_resource_specification


class DescribeOfferingResponse(TypedDict, closed=True):
    arn: NotRequired["capo_medialive.types.__string.__string"]
    """Unique offering ARN, e.g. 'arn:aws:medialive:us-west-2:123456789012:offering:87654321'"""
    currency_code: NotRequired["capo_medialive.types.__string.__string"]
    """Currency code for usagePrice and fixedPrice in ISO-4217 format, e.g. 'USD'"""
    duration: NotRequired["capo_medialive.types.__integer.__integer"]
    """Lease duration, e.g. '12'"""
    duration_units: NotRequired[
        "capo_medialive.types.offering_duration_units.OfferingDurationUnits"
    ]
    """Units for duration, e.g. 'MONTHS'"""
    fixed_price: NotRequired["capo_medialive.types.__double.__double"]
    """One-time charge for each reserved resource, e.g. '0.0' for a NO_UPFRONT offering"""
    offering_description: NotRequired["capo_medialive.types.__string.__string"]
    """Offering description, e.g. 'HD AVC output at 10-20 Mbps, 30 fps, and standard VQ in US West (Oregon)'"""
    offering_id: NotRequired["capo_medialive.types.__string.__string"]
    """Unique offering ID, e.g. '87654321'"""
    offering_type: NotRequired["capo_medialive.types.offering_type.OfferingType"]
    """Offering type, e.g. 'NO_UPFRONT'"""
    region: NotRequired["capo_medialive.types.__string.__string"]
    """AWS region, e.g. 'us-west-2'"""
    resource_specification: NotRequired[
        "capo_medialive.types.reservation_resource_specification.ReservationResourceSpecification"
    ]
    """Resource configuration details"""
    usage_price: NotRequired["capo_medialive.types.__double.__double"]
    """Recurring usage charge for each reserved resource, e.g. '157.0'"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeOfferingResponse:
    out: DescribeOfferingResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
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
    if data.get("fixedPrice") is not None:
        out["fixed_price"] = float(data["fixedPrice"])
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
    if data.get("resourceSpecification") is not None:
        import capo_medialive.types.reservation_resource_specification

        out["resource_specification"] = (
            capo_medialive.types.reservation_resource_specification._deserialize_json(
                data["resourceSpecification"]
            )
        )
    if data.get("usagePrice") is not None:
        out["usage_price"] = float(data["usagePrice"])
    return out
