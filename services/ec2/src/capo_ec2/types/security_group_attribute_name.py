"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupAttributeName``."""

from typing import Literal, TypeAlias

SecurityGroupAttributeName: TypeAlias = Literal["maxRules",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: SecurityGroupAttributeName) -> str:
    return value


def _serialize_ec2_query(
    value: SecurityGroupAttributeName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
