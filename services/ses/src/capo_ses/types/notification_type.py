"""Generated from Smithy shape ``com.amazonaws.ses#NotificationType``."""

from typing import Literal, TypeAlias

NotificationType: TypeAlias = Literal[
    "Bounce",
    "Complaint",
    "Delivery",
]


# --- awsQuery ser/de ---
def _to_query_text(value: NotificationType) -> str:
    return value


def _serialize_query(
    value: NotificationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
