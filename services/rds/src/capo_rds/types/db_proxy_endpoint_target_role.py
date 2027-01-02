"""Generated from Smithy shape ``com.amazonaws.rds#DBProxyEndpointTargetRole``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBProxyEndpointTargetRole: TypeAlias = Literal[
    "READ_WRITE",
    "READ_ONLY",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DBProxyEndpointTargetRole) -> str:
    return value


def _from_query_text(text: str) -> DBProxyEndpointTargetRole:
    return cast(DBProxyEndpointTargetRole, text)


def _serialize_query(
    value: DBProxyEndpointTargetRole, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DBProxyEndpointTargetRole:
    return _from_query_text(el.text or "")
