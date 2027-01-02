"""Generated from Smithy shape ``com.amazonaws.redshift#ReservedNodeExchangeStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

ReservedNodeExchangeStatusType: TypeAlias = Literal[
    "REQUESTED",
    "PENDING",
    "IN_PROGRESS",
    "RETRYING",
    "SUCCEEDED",
    "FAILED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ReservedNodeExchangeStatusType:
    return cast(ReservedNodeExchangeStatusType, text)


def _deserialize_query(el: Element) -> ReservedNodeExchangeStatusType:
    return _from_query_text(el.text or "")
