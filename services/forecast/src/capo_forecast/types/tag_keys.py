"""Generated from Smithy shape ``com.amazonaws.forecast#TagKeys``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.tag_key

TagKeys: TypeAlias = list["capo_forecast.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeys) -> list:
    return list(value)


def _redact_sensitive(value: TagKeys) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
