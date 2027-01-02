"""Generated from Smithy shape ``com.amazonaws.elasticache#UpdateActionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

UpdateActionStatus: TypeAlias = Literal[
    "not-applied",
    "waiting-to-start",
    "in-progress",
    "stopping",
    "stopped",
    "complete",
    "scheduling",
    "scheduled",
    "not-applicable",
]


# --- awsQuery ser/de ---
def _to_query_text(value: UpdateActionStatus) -> str:
    return value


def _from_query_text(text: str) -> UpdateActionStatus:
    return cast(UpdateActionStatus, text)


def _serialize_query(
    value: UpdateActionStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> UpdateActionStatus:
    return _from_query_text(el.text or "")
