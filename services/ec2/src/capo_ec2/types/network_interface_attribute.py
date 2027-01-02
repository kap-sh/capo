"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfaceAttribute``."""

from typing import Literal, TypeAlias

NetworkInterfaceAttribute: TypeAlias = Literal[
    "description",
    "groupSet",
    "sourceDestCheck",
    "attachment",
    "associatePublicIpAddress",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: NetworkInterfaceAttribute) -> str:
    return value


def _serialize_ec2_query(
    value: NetworkInterfaceAttribute, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))
