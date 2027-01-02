"""Generated from Smithy shape ``com.amazonaws.elasticache#ServiceUpdateStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

ServiceUpdateStatus: TypeAlias = Literal[
    "available",
    "cancelled",
    "expired",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ServiceUpdateStatus) -> str:
    return value


def _from_query_text(text: str) -> ServiceUpdateStatus:
    return cast(ServiceUpdateStatus, text)


def _serialize_query(
    value: ServiceUpdateStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ServiceUpdateStatus:
    return _from_query_text(el.text or "")
