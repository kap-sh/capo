"""Generated from Smithy shape ``com.amazonaws.autoscaling#RefreshStrategy``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

RefreshStrategy: TypeAlias = Literal[
    "Rolling",
    "ReplaceRootVolume",
]


# --- awsQuery ser/de ---
def _to_query_text(value: RefreshStrategy) -> str:
    return value


def _from_query_text(text: str) -> RefreshStrategy:
    return cast(RefreshStrategy, text)


def _serialize_query(
    value: RefreshStrategy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> RefreshStrategy:
    return _from_query_text(el.text or "")
