"""Generated from Smithy shape ``com.amazonaws.outposts#PricingOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.quote_pricing_type
    import capo_outposts.types.subscription_pricing_details


class PricingOption(TypedDict, closed=True):
    pricing_type: NotRequired["capo_outposts.types.quote_pricing_type.QuotePricingType"]
    """<p>The type of pricing model.</p>"""
    subscription_pricing_details: NotRequired[
        "capo_outposts.types.subscription_pricing_details.SubscriptionPricingDetails"
    ]
    """<p>The subscription pricing details for this pricing option.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PricingOption:
    out: PricingOption = {}  # type: ignore[typeddict-item]
    if data.get("PricingType") is not None:
        import capo_outposts.types.quote_pricing_type

        out["pricing_type"] = capo_outposts.types.quote_pricing_type._deserialize_json(
            data["PricingType"]
        )
    if data.get("SubscriptionPricingDetails") is not None:
        import capo_outposts.types.subscription_pricing_details

        out["subscription_pricing_details"] = (
            capo_outposts.types.subscription_pricing_details._deserialize_json(
                data["SubscriptionPricingDetails"]
            )
        )
    return out
