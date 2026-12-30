"""Generated from Smithy shape ``com.amazonaws.iam#ReportFormatType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

ReportFormatType: TypeAlias = Literal["text/csv",]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ReportFormatType:
    return cast(ReportFormatType, text)


def deserialize_query(el: Element) -> ReportFormatType:
    return from_query_text(el.text or "")
