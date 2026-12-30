"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareStatus``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

DataShareStatus: TypeAlias = Literal[
    "ACTIVE",
    "PENDING_AUTHORIZATION",
    "AUTHORIZED",
    "DEAUTHORIZED",
    "REJECTED",
    "AVAILABLE",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DataShareStatus:
    return cast(DataShareStatus, text)


def deserialize_query(el: Element) -> DataShareStatus:
    return from_query_text(el.text or "")
