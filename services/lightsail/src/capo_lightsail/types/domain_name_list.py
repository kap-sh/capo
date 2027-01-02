"""Generated from Smithy shape ``com.amazonaws.lightsail#DomainNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.domain_name

DomainNameList: TypeAlias = list["capo_lightsail.types.domain_name.DomainName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DomainNameList) -> list:
    return list(value)
