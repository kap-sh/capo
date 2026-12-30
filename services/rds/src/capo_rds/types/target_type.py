"""Generated from Smithy shape ``com.amazonaws.rds#TargetType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

TargetType: TypeAlias = Literal[
    "RDS_INSTANCE",
    "RDS_SERVERLESS_ENDPOINT",
    "TRACKED_CLUSTER",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> TargetType:
    return cast(TargetType, text)


def deserialize_query(el: Element) -> TargetType:
    return from_query_text(el.text or "")
