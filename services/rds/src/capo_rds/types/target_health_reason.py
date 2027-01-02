"""Generated from Smithy shape ``com.amazonaws.rds#TargetHealthReason``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

TargetHealthReason: TypeAlias = Literal[
    "UNREACHABLE",
    "CONNECTION_FAILED",
    "AUTH_FAILURE",
    "PENDING_PROXY_CAPACITY",
    "INVALID_REPLICATION_STATE",
    "PROMOTED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> TargetHealthReason:
    return cast(TargetHealthReason, text)


def _deserialize_query(el: Element) -> TargetHealthReason:
    return _from_query_text(el.text or "")
