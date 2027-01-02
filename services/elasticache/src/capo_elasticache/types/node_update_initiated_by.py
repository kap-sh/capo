"""Generated from Smithy shape ``com.amazonaws.elasticache#NodeUpdateInitiatedBy``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

NodeUpdateInitiatedBy: TypeAlias = Literal[
    "system",
    "customer",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> NodeUpdateInitiatedBy:
    return cast(NodeUpdateInitiatedBy, text)


def _deserialize_query(el: Element) -> NodeUpdateInitiatedBy:
    return _from_query_text(el.text or "")
