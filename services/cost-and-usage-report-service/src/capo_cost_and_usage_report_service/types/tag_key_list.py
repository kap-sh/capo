"""Generated from Smithy shape ``com.amazonaws.costandusagereportservice#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_and_usage_report_service.types.tag_key

TagKeyList: TypeAlias = list["capo_cost_and_usage_report_service.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeyList) -> list:
    return list(value)
