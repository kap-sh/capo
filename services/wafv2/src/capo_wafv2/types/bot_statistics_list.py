"""Generated from Smithy shape ``com.amazonaws.wafv2#BotStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.bot_statistics

BotStatisticsList: TypeAlias = list["capo_wafv2.types.bot_statistics.BotStatistics"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BotStatisticsList:
    import capo_wafv2.types.bot_statistics

    out: BotStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.bot_statistics._deserialize_aws_json_1_1(item))
    return out
