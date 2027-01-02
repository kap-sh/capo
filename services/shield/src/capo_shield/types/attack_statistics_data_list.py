"""Generated from Smithy shape ``com.amazonaws.shield#AttackStatisticsDataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.attack_statistics_data_item

AttackStatisticsDataList: TypeAlias = list[
    "capo_shield.types.attack_statistics_data_item.AttackStatisticsDataItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttackStatisticsDataList:
    import capo_shield.types.attack_statistics_data_item

    out: AttackStatisticsDataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_shield.types.attack_statistics_data_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AttackStatisticsDataList:
    import capo_shield.types.attack_statistics_data_item

    out: AttackStatisticsDataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_shield.types.attack_statistics_data_item._deserialize_cbor(item)
        )
    return out
