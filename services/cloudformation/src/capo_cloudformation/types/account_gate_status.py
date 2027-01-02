"""Generated from Smithy shape ``com.amazonaws.cloudformation#AccountGateStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AccountGateStatus: TypeAlias = Literal[
    "SUCCEEDED",
    "FAILED",
    "SKIPPED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AccountGateStatus:
    return cast(AccountGateStatus, text)


def _deserialize_query(el: Element) -> AccountGateStatus:
    return _from_query_text(el.text or "")
