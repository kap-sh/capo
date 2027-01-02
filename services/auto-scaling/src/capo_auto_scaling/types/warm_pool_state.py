"""Generated from Smithy shape ``com.amazonaws.autoscaling#WarmPoolState``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

WarmPoolState: TypeAlias = Literal[
    "Stopped",
    "Running",
    "Hibernated",
]


# --- awsQuery ser/de ---
def _to_query_text(value: WarmPoolState) -> str:
    return value


def _from_query_text(text: str) -> WarmPoolState:
    return cast(WarmPoolState, text)


def _serialize_query(
    value: WarmPoolState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> WarmPoolState:
    return _from_query_text(el.text or "")
