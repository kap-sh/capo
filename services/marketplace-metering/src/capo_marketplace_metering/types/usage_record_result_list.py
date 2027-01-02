"""Generated from Smithy shape ``com.amazonaws.marketplacemetering#UsageRecordResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_metering.types.usage_record_result

UsageRecordResultList: TypeAlias = list[
    "capo_marketplace_metering.types.usage_record_result.UsageRecordResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UsageRecordResultList:
    import capo_marketplace_metering.types.usage_record_result

    out: UsageRecordResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_metering.types.usage_record_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
