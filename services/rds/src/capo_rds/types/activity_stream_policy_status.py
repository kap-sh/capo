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
def _from_query_text(text: str) -> ActivityStreamPolicyStatus:
    return cast(ActivityStreamPolicyStatus, text)


def _deserialize_query(el: Element) -> ActivityStreamPolicyStatus:
    return _from_query_text(el.text or "")
