"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageDataSourceResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.usage_data_source_result

UsageDataSourceResultList: TypeAlias = list[
    "capo_guardduty.types.usage_data_source_result.UsageDataSourceResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UsageDataSourceResultList:
    import capo_guardduty.types.usage_data_source_result

    out: UsageDataSourceResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.usage_data_source_result._deserialize_json(item)
        )
    return out
