"""Generated from Smithy shape ``com.amazonaws.ses#CustomMailFromStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

CustomMailFromStatus: TypeAlias = Literal[
    "Pending",
    "Success",
    "Failed",
    "TemporaryFailure",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> CustomMailFromStatus:
    return cast(CustomMailFromStatus, text)


def _deserialize_query(el: Element) -> CustomMailFromStatus:
    return _from_query_text(el.text or "")
