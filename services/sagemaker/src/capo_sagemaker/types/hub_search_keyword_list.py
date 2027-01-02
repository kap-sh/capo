"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubSearchKeywordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_search_keyword

HubSearchKeywordList: TypeAlias = list[
    "capo_sagemaker.types.hub_search_keyword.HubSearchKeyword"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HubSearchKeywordList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> HubSearchKeywordList:
    return [item for item in data if item is not None]
