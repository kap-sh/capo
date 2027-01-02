"""Generated from Smithy shape ``com.amazonaws.iam#ReportFormatType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

ReportFormatType: TypeAlias = Literal["text/csv",]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ReportFormatType:
    return cast(ReportFormatType, text)


def _deserialize_query(el: Element) -> ReportFormatType:
    return _from_query_text(el.text or "")
