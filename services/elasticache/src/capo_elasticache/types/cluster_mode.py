"""Generated from Smithy shape ``com.amazonaws.elasticache#ClusterMode``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

ClusterMode: TypeAlias = Literal[
    "enabled",
    "disabled",
    "compatible",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ClusterMode) -> str:
    return value


def _from_query_text(text: str) -> ClusterMode:
    return cast(ClusterMode, text)


def _serialize_query(
    value: ClusterMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ClusterMode:
    return _from_query_text(el.text or "")
