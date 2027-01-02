"""Generated from Smithy shape ``com.amazonaws.outposts#CapacitySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.quote_capacity_list


class CapacitySummary(TypedDict, closed=True):
    existing_capacities: NotRequired[
        "capo_outposts.types.quote_capacity_list.QuoteCapacityList"
    ]
    """<p>The existing capacities on the Outpost before the quote is fulfilled.</p>"""
    final_capacities: NotRequired[
        "capo_outposts.types.quote_capacity_list.QuoteCapacityList"
    ]
    """<p>The final capacities on the Outpost after the quote is fulfilled.</p>"""
    capacity_change: NotRequired[
        "capo_outposts.types.quote_capacity_list.QuoteCapacityList"
    ]
    """<p>The change in capacity between the existing and final state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CapacitySummary:
    out: CapacitySummary = {}  # type: ignore[typeddict-item]
    if data.get("ExistingCapacities") is not None:
        import capo_outposts.types.quote_capacity_list

        out["existing_capacities"] = (
            capo_outposts.types.quote_capacity_list._deserialize_json(
                data["ExistingCapacities"]
            )
        )
    if data.get("FinalCapacities") is not None:
        import capo_outposts.types.quote_capacity_list

        out["final_capacities"] = (
            capo_outposts.types.quote_capacity_list._deserialize_json(
                data["FinalCapacities"]
            )
        )
    if data.get("CapacityChange") is not None:
        import capo_outposts.types.quote_capacity_list

        out["capacity_change"] = (
            capo_outposts.types.quote_capacity_list._deserialize_json(
                data["CapacityChange"]
            )
        )
    return out
