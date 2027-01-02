"""Generated from Smithy shape ``com.amazonaws.autoscaling#DeletionProtection``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

DeletionProtection: TypeAlias = Literal[
    "none",
    "prevent-force-deletion",
    "prevent-all-deletion",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DeletionProtection) -> str:
    return value


def _from_query_text(text: str) -> DeletionProtection:
    return cast(DeletionProtection, text)


def _serialize_query(
    value: DeletionProtection, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DeletionProtection:
    return _from_query_text(el.text or "")
