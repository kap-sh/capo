"""Generated from Smithy shape ``com.amazonaws.kendra#RetrieveResultItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.retrieve_result_item

RetrieveResultItemList: TypeAlias = list[
    "capo_kendra.types.retrieve_result_item.RetrieveResultItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RetrieveResultItemList:
    import capo_kendra.types.retrieve_result_item

    out: RetrieveResultItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.retrieve_result_item._deserialize_aws_json_1_1(item)
        )
    return out
