"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentReportContentType``."""

from typing import Literal, TypeAlias, cast

"""<p>The media type of a prepared assessment report.</p>"""
AssessmentReportContentType: TypeAlias = Literal["application/pdf",]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AssessmentReportContentType:
    return cast(AssessmentReportContentType, data)
