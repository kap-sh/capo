"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Offering``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.duration_units
    import capo_mediaconnect.types.price_units
    import capo_mediaconnect.types.resource_specification


class Offering(TypedDict, closed=True):
    currency_code: NotRequired["str"]
    """<p> The type of currency that is used for billing. The currencyCode used for all reservations is US dollars.</p>"""
    duration: NotRequired["int"]
    """<p> The length of time that your reservation would be active.</p>"""
    duration_units: NotRequired["capo_mediaconnect.types.duration_units.DurationUnits"]
    """<p> The unit of measurement for the duration of the offering.</p>"""
    offering_arn: NotRequired["str"]
    """<p> The Amazon Resource Name (ARN) that MediaConnect assigns to the offering.</p>"""
    offering_description: NotRequired["str"]
    """<p> A description of the offering.</p>"""
    price_per_unit: NotRequired["str"]
    """<p> The cost of a single unit. This value, in combination with priceUnits, makes up the rate.</p>"""
    price_units: NotRequired["capo_mediaconnect.types.price_units.PriceUnits"]
    """<p> The unit of measurement that is used for billing. This value, in combination with pricePerUnit, makes up the rate.</p>"""
    resource_specification: NotRequired[
        "capo_mediaconnect.types.resource_specification.ResourceSpecification"
    ]
    """<p> A definition of the amount of outbound bandwidth that you would be reserving if you purchase the offering.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Offering:
    out: Offering = {}  # type: ignore[typeddict-item]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("duration") is not None:
        out["duration"] = data["duration"]
    if data.get("durationUnits") is not None:
        import capo_mediaconnect.types.duration_units

        out["duration_units"] = (
            capo_mediaconnect.types.duration_units._deserialize_json(
                data["durationUnits"]
            )
        )
    if data.get("offeringArn") is not None:
        out["offering_arn"] = data["offeringArn"]
    if data.get("offeringDescription") is not None:
        out["offering_description"] = data["offeringDescription"]
    if data.get("pricePerUnit") is not None:
        out["price_per_unit"] = data["pricePerUnit"]
    if data.get("priceUnits") is not None:
        import capo_mediaconnect.types.price_units

        out["price_units"] = capo_mediaconnect.types.price_units._deserialize_json(
            data["priceUnits"]
        )
    if data.get("resourceSpecification") is not None:
        import capo_mediaconnect.types.resource_specification

        out["resource_specification"] = (
            capo_mediaconnect.types.resource_specification._deserialize_json(
                data["resourceSpecification"]
            )
        )
    return out
