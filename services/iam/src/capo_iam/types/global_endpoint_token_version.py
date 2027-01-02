"""Generated from Smithy shape ``com.amazonaws.iam#globalEndpointTokenVersion``."""

from typing import Literal, TypeAlias

globalEndpointTokenVersion: TypeAlias = Literal[
    "v1Token",
    "v2Token",
]


# --- awsQuery ser/de ---
def _to_query_text(value: globalEndpointTokenVersion) -> str:
    return value


def _serialize_query(
    value: globalEndpointTokenVersion, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
