"""Generated from Smithy shape ``com.amazonaws.ec2#ReservedCapacityFallbackMarketTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reserved_capacity_fallback_market_type

ReservedCapacityFallbackMarketTypeList: TypeAlias = list[
    "capo_ec2.types.reserved_capacity_fallback_market_type.ReservedCapacityFallbackMarketType"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReservedCapacityFallbackMarketTypeList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.reserved_capacity_fallback_market_type

        capo_ec2.types.reserved_capacity_fallback_market_type._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_ec2_query(el: Element) -> ReservedCapacityFallbackMarketTypeList:
    import capo_ec2.types.reserved_capacity_fallback_market_type

    out: ReservedCapacityFallbackMarketTypeList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.reserved_capacity_fallback_market_type._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ReservedCapacityFallbackMarketTypeList:
    import capo_ec2.types.reserved_capacity_fallback_market_type

    out: ReservedCapacityFallbackMarketTypeList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.reserved_capacity_fallback_market_type._deserialize_ec2_query(
                child
            )
        )
    return out
