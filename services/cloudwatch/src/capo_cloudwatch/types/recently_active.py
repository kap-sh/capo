"""Generated from Smithy shape ``com.amazonaws.cloudwatch#RecentlyActive``."""

from typing import Literal, TypeAlias

RecentlyActive: TypeAlias = Literal["PT3H",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RecentlyActive) -> str:
    return value


# --- awsQuery ser/de ---
def _to_query_text(value: RecentlyActive) -> str:
    return value


def _serialize_query(
    value: RecentlyActive, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RecentlyActive) -> str:
    return value
