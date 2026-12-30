"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RemoveIpamPoolEnum``."""

from typing import Literal, TypeAlias

RemoveIpamPoolEnum: TypeAlias = Literal["ipv4",]


# --- awsQuery ser/de ---
def to_query_text(value: RemoveIpamPoolEnum) -> str:
    return value


def serialize_query(
    value: RemoveIpamPoolEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
