"""Generated from Smithy shape ``com.amazonaws.wafv2#ApiPatternDomainList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.domain_string

ApiPatternDomainList: TypeAlias = list["capo_wafv2.types.domain_string.DomainString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApiPatternDomainList) -> list:
    return list(value)
