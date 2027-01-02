"""Generated from Smithy shape ``com.amazonaws.route53resolver#DomainListType``."""

from typing import Literal, TypeAlias, cast

DomainListType: TypeAlias = Literal[
    "THREAT",
    "CONTENT",
    "AUTOALLOWLIST",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> DomainListType:
    return cast(DomainListType, data)
