"""Generated from Smithy shape ``com.amazonaws.rds#TargetConnectionNetworkType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

TargetConnectionNetworkType: TypeAlias = Literal[
    "IPV4",
    "IPV6",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TargetConnectionNetworkType) -> str:
    return value


def _from_query_text(text: str) -> TargetConnectionNetworkType:
    return cast(TargetConnectionNetworkType, text)


def _serialize_query(
    value: TargetConnectionNetworkType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TargetConnectionNetworkType:
    return _from_query_text(el.text or "")
