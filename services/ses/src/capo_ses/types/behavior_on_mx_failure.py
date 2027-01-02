"""Generated from Smithy shape ``com.amazonaws.ses#BehaviorOnMXFailure``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

BehaviorOnMXFailure: TypeAlias = Literal[
    "UseDefaultValue",
    "RejectMessage",
]


# --- awsQuery ser/de ---
def _to_query_text(value: BehaviorOnMXFailure) -> str:
    return value


def _from_query_text(text: str) -> BehaviorOnMXFailure:
    return cast(BehaviorOnMXFailure, text)


def _serialize_query(
    value: BehaviorOnMXFailure, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> BehaviorOnMXFailure:
    return _from_query_text(el.text or "")
