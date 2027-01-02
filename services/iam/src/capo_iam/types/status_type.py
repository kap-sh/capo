"""Generated from Smithy shape ``com.amazonaws.iam#statusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

statusType: TypeAlias = Literal[
    "Active",
    "Inactive",
    "Expired",
]


# --- awsQuery ser/de ---
def _to_query_text(value: statusType) -> str:
    return value


def _from_query_text(text: str) -> statusType:
    return cast(statusType, text)


def _serialize_query(
    value: statusType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> statusType:
    return _from_query_text(el.text or "")
