"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentReportS3ReportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.experiment_report_s3_report

ExperimentReportS3ReportList: TypeAlias = list[
    "capo_fis.types.experiment_report_s3_report.ExperimentReportS3Report"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExperimentReportS3ReportList:
    import capo_fis.types.experiment_report_s3_report

    out: ExperimentReportS3ReportList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fis.types.experiment_report_s3_report._deserialize_json(item))
    return out
