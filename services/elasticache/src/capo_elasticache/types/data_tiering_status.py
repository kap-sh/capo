"""Generated from Smithy shape ``com.amazonaws.elasticache#DataTieringStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

DataTieringStatus: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> DataTieringStatus:
    return cast(DataTieringStatus, text)


def _deserialize_query(el: Element) -> DataTieringStatus:
    return _from_query_text(el.text or "")
