"""Generated from Smithy shape ``com.amazonaws.redshift#UsageLimitLimitType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

UsageLimitLimitType: TypeAlias = Literal[
    "time",
    "data-scanned",
]


# --- awsQuery ser/de ---
def _to_query_text(value: UsageLimitLimitType) -> str:
    return value


def _from_query_text(text: str) -> UsageLimitLimitType:
    return cast(UsageLimitLimitType, text)


def _serialize_query(
    value: UsageLimitLimitType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> UsageLimitLimitType:
    return _from_query_text(el.text or "")
