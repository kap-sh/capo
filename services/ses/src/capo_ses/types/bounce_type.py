"""Generated from Smithy shape ``com.amazonaws.ses#BounceType``."""

from typing import Literal, TypeAlias

BounceType: TypeAlias = Literal[
    "DoesNotExist",
    "MessageTooLarge",
    "ExceededQuota",
    "ContentRejected",
    "Undefined",
    "TemporaryFailure",
]


# --- awsQuery ser/de ---
def _to_query_text(value: BounceType) -> str:
    return value


def _serialize_query(
    value: BounceType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
