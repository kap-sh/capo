"""Generated from Smithy shape ``com.amazonaws.ses#VerificationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

VerificationStatus: TypeAlias = Literal[
    "Pending",
    "Success",
    "Failed",
    "TemporaryFailure",
    "NotStarted",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> VerificationStatus:
    return cast(VerificationStatus, text)


def deserialize_query(el: Element) -> VerificationStatus:
    return from_query_text(el.text or "")
