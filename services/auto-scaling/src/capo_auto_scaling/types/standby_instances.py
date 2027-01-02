"""Generated from Smithy shape ``com.amazonaws.autoscaling#StandbyInstances``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

StandbyInstances: TypeAlias = Literal[
    "Terminate",
    "Ignore",
    "Wait",
]


# --- awsQuery ser/de ---
def _to_query_text(value: StandbyInstances) -> str:
    return value


def _from_query_text(text: str) -> StandbyInstances:
    return cast(StandbyInstances, text)


def _serialize_query(
    value: StandbyInstances, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> StandbyInstances:
    return _from_query_text(el.text or "")
