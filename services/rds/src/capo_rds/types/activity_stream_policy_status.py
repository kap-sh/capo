"""Generated from Smithy shape ``com.amazonaws.rds#ActivityStreamPolicyStatus``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

ActivityStreamPolicyStatus: TypeAlias = Literal[
    "locked",
    "unlocked",
    "locking-policy",
    "unlocking-policy",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ActivityStreamPolicyStatus:
    return cast(ActivityStreamPolicyStatus, text)


def deserialize_query(el: Element) -> ActivityStreamPolicyStatus:
    return from_query_text(el.text or "")
