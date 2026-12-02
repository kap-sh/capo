"""Generated from Smithy shape ``com.amazonaws.wafv2#DomainList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.domain_string

DomainList: TypeAlias = list["capo_wafv2.types.domain_string.DomainString"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DomainList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> DomainList:
    return [item for item in data if item is not None]
