"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RemoveIpamPoolEnum``."""

from typing import Literal, TypeAlias

RemoveIpamPoolEnum: TypeAlias = Literal["ipv4",]


# --- awsQuery ser/de ---
def _to_query_text(value: RemoveIpamPoolEnum) -> str:
    return value


def _serialize_query(
    value: RemoveIpamPoolEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
