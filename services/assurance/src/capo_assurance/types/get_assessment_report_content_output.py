"""Generated from Smithy shape ``com.amazonaws.assurance#GetAssessmentReportContentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_report_content
    import capo_assurance.types.assessment_report_content_type


class GetAssessmentReportContentOutput(TypedDict, closed=True):
    content: "capo_assurance.types.assessment_report_content.AssessmentReportContent"
    """<p>The report file.</p>"""
    content_type: "capo_assurance.types.assessment_report_content_type.AssessmentReportContentType"
    """<p>The media type of the report. The only value is <code>PDF</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetAssessmentReportContentOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.assessment_report_content

    out["content"] = capo_assurance.types.assessment_report_content.serialize_cbor(
        value["content"]
    )
    import capo_assurance.types.assessment_report_content_type

    out["contentType"] = (
        capo_assurance.types.assessment_report_content_type.serialize_cbor(
            value["content_type"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> GetAssessmentReportContentOutput:
    out: GetAssessmentReportContentOutput = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        import capo_assurance.types.assessment_report_content

        out["content"] = (
            capo_assurance.types.assessment_report_content.deserialize_cbor(
                data["content"]
            )
        )
    else:
        out["content"] = b""
    if data.get("contentType") is not None:
        import capo_assurance.types.assessment_report_content_type

        out["content_type"] = (
            capo_assurance.types.assessment_report_content_type.deserialize_cbor(
                data["contentType"]
            )
        )
    else:
        import typing

        out["content_type"] = typing.cast(
            "capo_assurance.types.assessment_report_content_type.AssessmentReportContentType",
            "",
        )
    return out


def redact_sensitive(value: GetAssessmentReportContentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
