"""Generated from Smithy shape ``com.amazonaws.wafregional#ManagedKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.managed_key

ManagedKeys: TypeAlias = list["capo_waf_regional.types.managed_key.ManagedKey"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedKeys:
    return [item for item in data if item is not None]
