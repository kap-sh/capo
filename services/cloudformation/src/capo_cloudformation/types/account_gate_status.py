"""Generated from Smithy shape ``com.amazonaws.cloudformation#AccountGateStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AccountGateStatus: TypeAlias = Literal[
    "SUCCEEDED",
    "FAILED",
    "SKIPPED",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> AccountGateStatus:
    return cast(AccountGateStatus, text)


def deserialize_query(el: Element) -> AccountGateStatus:
    return from_query_text(el.text or "")
