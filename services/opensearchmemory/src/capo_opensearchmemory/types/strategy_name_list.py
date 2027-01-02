"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#StrategyNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchmemory.types.strategy_name

StrategyNameList: TypeAlias = list[
    "capo_opensearchmemory.types.strategy_name.StrategyName"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StrategyNameList) -> list:
    return list(value)
