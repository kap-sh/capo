"""Generated from Smithy shape ``com.amazonaws.elasticache#ServiceUpdateType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

ServiceUpdateType: TypeAlias = Literal["security-update",]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ServiceUpdateType:
    return cast(ServiceUpdateType, text)


def _deserialize_query(el: Element) -> ServiceUpdateType:
    return _from_query_text(el.text or "")
