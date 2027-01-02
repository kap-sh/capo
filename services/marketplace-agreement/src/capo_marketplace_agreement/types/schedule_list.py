"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ScheduleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.schedule_item

ScheduleList: TypeAlias = list[
    "capo_marketplace_agreement.types.schedule_item.ScheduleItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ScheduleList:
    import capo_marketplace_agreement.types.schedule_item

    out: ScheduleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.schedule_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ScheduleList:
    import capo_marketplace_agreement.types.schedule_item

    out: ScheduleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.schedule_item._deserialize_cbor(item)
        )
    return out
