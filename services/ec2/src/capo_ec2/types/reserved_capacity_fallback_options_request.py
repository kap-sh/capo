"""Generated from Smithy shape ``com.amazonaws.ec2#ReservedCapacityFallbackOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.reserved_capacity_fallback_market_type_list


class ReservedCapacityFallbackOptionsRequest(TypedDict, closed=True):
    market_types: NotRequired[
        "capo_ec2.types.reserved_capacity_fallback_market_type_list.ReservedCapacityFallbackMarketTypeList"
    ]
    """<p>The instance purchasing options to fall back to when the reserved capacity is not enough to meet the target capacity. The only supported value is <code>on-demand</code>, which launches On-Demand Instances to fulfill the remaining target capacity.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReservedCapacityFallbackOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "market_types" in value:
        import capo_ec2.types.reserved_capacity_fallback_market_type_list

        capo_ec2.types.reserved_capacity_fallback_market_type_list._serialize_ec2_query(
            value["market_types"], pairs, f"{key_prefix}MarketType"
        )
