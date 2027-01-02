"""Generated from Smithy shape ``com.amazonaws.lightsail#SubjectAlternativeNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.domain_name

SubjectAlternativeNameList: TypeAlias = list[
    "capo_lightsail.types.domain_name.DomainName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubjectAlternativeNameList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> SubjectAlternativeNameList:
    return [item for item in data if item is not None]
