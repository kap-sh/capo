"""Generated from Smithy shape ``com.amazonaws.lightsail#SetupDomainNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.setup_domain_name

SetupDomainNameList: TypeAlias = list[
    "capo_lightsail.types.setup_domain_name.SetupDomainName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SetupDomainNameList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SetupDomainNameList:
    return [item for item in data if item is not None]
