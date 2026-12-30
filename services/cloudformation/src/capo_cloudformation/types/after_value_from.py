"""Generated from Smithy shape ``com.amazonaws.cloudformation#AfterValueFrom``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AfterValueFrom: TypeAlias = Literal["TEMPLATE",]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> AfterValueFrom:
    return cast(AfterValueFrom, text)


def deserialize_query(el: Element) -> AfterValueFrom:
    return from_query_text(el.text or "")
