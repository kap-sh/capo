"""Generated from Smithy shape ``com.amazonaws.cloudformation#AfterValueFrom``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

AfterValueFrom: TypeAlias = Literal["TEMPLATE",]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> AfterValueFrom:
    return cast(AfterValueFrom, text)


def _deserialize_query(el: Element) -> AfterValueFrom:
    return _from_query_text(el.text or "")
