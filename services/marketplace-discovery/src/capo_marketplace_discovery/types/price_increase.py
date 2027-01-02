"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PriceIncrease``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError
from capo_marketplace_discovery.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.fixed_percentage
    import capo_marketplace_discovery.types.percentage_range


class PriceIncreaseFixedPercentageMember(TypedDict, closed=True):
    fixedPercentage: "capo_marketplace_discovery.types.fixed_percentage.FixedPercentage"


class PriceIncreasePercentageRangeMember(TypedDict, closed=True):
    percentageRange: "capo_marketplace_discovery.types.percentage_range.PercentageRange"


PriceIncrease: TypeAlias = (
    PriceIncreaseFixedPercentageMember
    | PriceIncreasePercentageRangeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PriceIncrease:
    if data.get("fixedPercentage") is not None:
        import capo_marketplace_discovery.types.fixed_percentage

        return {
            "fixedPercentage": capo_marketplace_discovery.types.fixed_percentage._deserialize_json(
                data["fixedPercentage"]
            )
        }
    elif data.get("percentageRange") is not None:
        import capo_marketplace_discovery.types.percentage_range

        return {
            "percentageRange": capo_marketplace_discovery.types.percentage_range._deserialize_json(
                data["percentageRange"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PriceIncrease: no recognized variant key")
