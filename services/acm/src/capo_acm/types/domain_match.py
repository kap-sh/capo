"""Generated from Smithy shape ``com.amazonaws.acm#DomainMatch``."""

from typing import Literal, TypeAlias, cast

"""How a domain name is matched. Values can be added; clients must accept values they do not know."""
DomainMatch: TypeAlias = Literal[
    "EQUALS",
    "IN_DOMAIN",
    "CONTAINS",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DomainMatch) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> DomainMatch:
    return cast(DomainMatch, data)
