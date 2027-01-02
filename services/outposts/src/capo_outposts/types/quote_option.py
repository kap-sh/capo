"""Generated from Smithy shape ``com.amazonaws.outposts#QuoteOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.capacity_summary
    import capo_outposts.types.pricing_option_list
    import capo_outposts.types.quote_capacity_list
    import capo_outposts.types.quote_option_identifier
    import capo_outposts.types.quote_specification_list


class QuoteOption(TypedDict, closed=True):
    quote_option_identifier: NotRequired[
        "capo_outposts.types.quote_option_identifier.QuoteOptionIdentifier"
    ]
    """<p>The ID of the quote option.</p>"""
    capacities: NotRequired["capo_outposts.types.quote_capacity_list.QuoteCapacityList"]
    """<p>The capacities included in this quote option.</p>"""
    capacity_summary: NotRequired[
        "capo_outposts.types.capacity_summary.CapacitySummary"
    ]
    """<p>A summary of the existing, final, and changed capacity for this quote option.</p>"""
    specifications: NotRequired[
        "capo_outposts.types.quote_specification_list.QuoteSpecificationList"
    ]
    """<p>The physical specifications for the racks or servers in this quote option.</p>"""
    pricing_options: NotRequired[
        "capo_outposts.types.pricing_option_list.PricingOptionList"
    ]
    """<p>The pricing options for this quote option.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuoteOption:
    out: QuoteOption = {}  # type: ignore[typeddict-item]
    if data.get("QuoteOptionIdentifier") is not None:
        out["quote_option_identifier"] = data["QuoteOptionIdentifier"]
    if data.get("Capacities") is not None:
        import capo_outposts.types.quote_capacity_list

        out["capacities"] = capo_outposts.types.quote_capacity_list._deserialize_json(
            data["Capacities"]
        )
    if data.get("CapacitySummary") is not None:
        import capo_outposts.types.capacity_summary

        out["capacity_summary"] = (
            capo_outposts.types.capacity_summary._deserialize_json(
                data["CapacitySummary"]
            )
        )
    if data.get("Specifications") is not None:
        import capo_outposts.types.quote_specification_list

        out["specifications"] = (
            capo_outposts.types.quote_specification_list._deserialize_json(
                data["Specifications"]
            )
        )
    if data.get("PricingOptions") is not None:
        import capo_outposts.types.pricing_option_list

        out["pricing_options"] = (
            capo_outposts.types.pricing_option_list._deserialize_json(
                data["PricingOptions"]
            )
        )
    return out
