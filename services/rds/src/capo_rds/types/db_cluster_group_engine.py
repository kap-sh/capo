"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupEngine``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBClusterGroupEngine: TypeAlias = Literal[
    "aurora-postgresql",
    "aurora-mysql",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> DBClusterGroupEngine:
    return cast(DBClusterGroupEngine, text)


def _deserialize_query(el: Element) -> DBClusterGroupEngine:
    return _from_query_text(el.text or "")
