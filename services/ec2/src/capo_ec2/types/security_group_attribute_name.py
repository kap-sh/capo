"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupAttributeName``."""

from typing import Literal, TypeAlias

SecurityGroupAttributeName: TypeAlias = Literal["maxRules",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: SecurityGroupAttributeName) -> str:
    return value


def serialize_ec2_query(
    value: SecurityGroupAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))
