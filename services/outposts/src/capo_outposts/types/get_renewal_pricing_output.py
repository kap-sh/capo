"""Generated from Smithy shape ``com.amazonaws.outposts#GetRenewalPricingOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.pricing_option_list
    import capo_outposts.types.pricing_result


class GetRenewalPricingOutput(TypedDict, closed=True):
    pricing_result: NotRequired["capo_outposts.types.pricing_result.PricingResult"]
    """<p>The result of the pricing request.</p>"""
    pricing_options: NotRequired[
        "capo_outposts.types.pricing_option_list.PricingOptionList"
    ]
    """<p>The pricing options for the specified Outpost.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRenewalPricingOutput:
    out: GetRenewalPricingOutput = {}  # type: ignore[typeddict-item]
    if data.get("PricingResult") is not None:
        import capo_outposts.types.pricing_result

        out["pricing_result"] = capo_outposts.types.pricing_result._deserialize_json(
            data["PricingResult"]
        )
    if data.get("PricingOptions") is not None:
        import capo_outposts.types.pricing_option_list

        out["pricing_options"] = (
            capo_outposts.types.pricing_option_list._deserialize_json(
                data["PricingOptions"]
            )
        )
    return out
