"""Generated from Smithy shape ``com.amazonaws.wafv2#SourceStatisticsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.source_statistics

SourceStatisticsList: TypeAlias = list[
    "capo_wafv2.types.source_statistics.SourceStatistics"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SourceStatisticsList:
    import capo_wafv2.types.source_statistics

    out: SourceStatisticsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.source_statistics._deserialize_aws_json_1_1(item))
    return out
