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
def _from_query_text(text: str) -> DataShareStatus:
    return cast(DataShareStatus, text)


def _deserialize_query(el: Element) -> DataShareStatus:
    return _from_query_text(el.text or "")
