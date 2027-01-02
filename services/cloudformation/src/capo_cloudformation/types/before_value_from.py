"""Generated from Smithy shape ``com.amazonaws.cloudformation#BeforeValueFrom``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

BeforeValueFrom: TypeAlias = Literal[
    "PREVIOUS_DEPLOYMENT_STATE",
    "ACTUAL_STATE",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> BeforeValueFrom:
    return cast(BeforeValueFrom, text)


def _deserialize_query(el: Element) -> BeforeValueFrom:
    return _from_query_text(el.text or "")
