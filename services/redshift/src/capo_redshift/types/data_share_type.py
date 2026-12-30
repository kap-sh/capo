"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

DataShareType: TypeAlias = Literal["INTERNAL",]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DataShareType:
    return cast(DataShareType, text)


def deserialize_query(el: Element) -> DataShareType:
    return from_query_text(el.text or "")
