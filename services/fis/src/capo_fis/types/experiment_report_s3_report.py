"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentReportS3Report``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_report_s3_report_arn
    import capo_fis.types.experiment_report_s3_report_type


class ExperimentReportS3Report(TypedDict, closed=True):
    arn: NotRequired[
        "capo_fis.types.experiment_report_s3_report_arn.ExperimentReportS3ReportArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the generated report.</p>"""
    report_type: NotRequired[
        "capo_fis.types.experiment_report_s3_report_type.ExperimentReportS3ReportType"
    ]
    """<p>The report type for the experiment report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentReportS3Report:
    out: ExperimentReportS3Report = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("reportType") is not None:
        out["report_type"] = data["reportType"]
    return out
