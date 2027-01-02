"""Generated from Smithy shape ``com.amazonaws.elasticache#PendingAutomaticFailoverStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

PendingAutomaticFailoverStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> PendingAutomaticFailoverStatus:
    return cast(PendingAutomaticFailoverStatus, text)


def _deserialize_query(el: Element) -> PendingAutomaticFailoverStatus:
    return _from_query_text(el.text or "")
