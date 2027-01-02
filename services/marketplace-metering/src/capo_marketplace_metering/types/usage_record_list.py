"""Generated from Smithy shape ``com.amazonaws.marketplacemetering#UsageRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_metering.types.usage_record

UsageRecordList: TypeAlias = list[
    "capo_marketplace_metering.types.usage_record.UsageRecord"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UsageRecordList) -> list:
    import capo_marketplace_metering.types.usage_record

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_metering.types.usage_record._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> UsageRecordList:
    import capo_marketplace_metering.types.usage_record

    out: UsageRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_metering.types.usage_record._deserialize_aws_json_1_1(item)
        )
    return out
