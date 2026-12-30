"""Generated from Smithy shape ``com.amazonaws.elasticache#DataTieringStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

DataTieringStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DataTieringStatus:
    return cast(DataTieringStatus, text)


def deserialize_query(el: Element) -> DataTieringStatus:
    return from_query_text(el.text or "")
