"""Generated from Smithy shape ``com.amazonaws.redshift#UsageLimitPeriod``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

UsageLimitPeriod: TypeAlias = Literal[
    "daily",
    "weekly",
    "monthly",
]


# --- awsQuery ser/de ---
def _to_query_text(value: UsageLimitPeriod) -> str:
    return value


def _from_query_text(text: str) -> UsageLimitPeriod:
    return cast(UsageLimitPeriod, text)


def _serialize_query(
    value: UsageLimitPeriod, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> UsageLimitPeriod:
    return _from_query_text(el.text or "")
