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
def _from_query_text(text: str) -> VerificationStatus:
    return cast(VerificationStatus, text)


def _deserialize_query(el: Element) -> VerificationStatus:
    return _from_query_text(el.text or "")
