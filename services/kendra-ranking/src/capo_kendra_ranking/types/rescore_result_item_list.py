"""Generated from Smithy shape ``com.amazonaws.kendraranking#RescoreResultItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra_ranking.types.rescore_result_item

RescoreResultItemList: TypeAlias = list[
    "capo_kendra_ranking.types.rescore_result_item.RescoreResultItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RescoreResultItemList:
    import capo_kendra_ranking.types.rescore_result_item

    out: RescoreResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra_ranking.types.rescore_result_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RescoreResultItemList:
    import capo_kendra_ranking.types.rescore_result_item

    out: RescoreResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra_ranking.types.rescore_result_item._deserialize_cbor(item)
        )
    return out
