"""Generated from Smithy shape ``com.amazonaws.iam#ReportContentType``."""

import base64
from typing import TypeAlias

from capo_iam._protocol.xml import Element

ReportContentType: TypeAlias = bytes


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ReportContentType:
    return base64.b64decode(text)


def deserialize_query(el: Element) -> ReportContentType:
    return from_query_text(el.text or "")
