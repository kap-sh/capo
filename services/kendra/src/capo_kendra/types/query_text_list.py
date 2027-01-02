"""Generated from Smithy shape ``com.amazonaws.kendra#QueryTextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.query_text

QueryTextList: TypeAlias = list["capo_kendra.types.query_text.QueryText"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QueryTextList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> QueryTextList:
    return [item for item in data if item is not None]
