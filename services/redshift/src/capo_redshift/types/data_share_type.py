"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

DataShareType: TypeAlias = Literal["INTERNAL",]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> DataShareType:
    return cast(DataShareType, text)


def _deserialize_query(el: Element) -> DataShareType:
    return _from_query_text(el.text or "")
