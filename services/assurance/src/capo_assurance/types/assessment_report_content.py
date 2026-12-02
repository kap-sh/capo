"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentReportContent``."""

from typing import TypeAlias

"""<p>The bytes of a prepared assessment report.</p>"""
AssessmentReportContent: TypeAlias = bytes


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AssessmentReportContent) -> AssessmentReportContent:
    return value


def deserialize_cbor(data: AssessmentReportContent) -> AssessmentReportContent:
    return data
