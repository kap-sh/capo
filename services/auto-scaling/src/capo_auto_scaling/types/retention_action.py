"""Generated from Smithy shape ``com.amazonaws.autoscaling#RetentionAction``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

RetentionAction: TypeAlias = Literal[
    "retain",
    "terminate",
]


# --- awsQuery ser/de ---
def _to_query_text(value: RetentionAction) -> str:
    return value


def _from_query_text(text: str) -> RetentionAction:
    return cast(RetentionAction, text)


def _serialize_query(
    value: RetentionAction, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> RetentionAction:
    return _from_query_text(el.text or "")
