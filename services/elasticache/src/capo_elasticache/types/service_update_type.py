"""Generated from Smithy shape ``com.amazonaws.elasticache#ServiceUpdateType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

ServiceUpdateType: TypeAlias = Literal["security-update",]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ServiceUpdateType:
    return cast(ServiceUpdateType, text)


def deserialize_query(el: Element) -> ServiceUpdateType:
    return from_query_text(el.text or "")
