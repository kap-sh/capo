"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ReportOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError
from capo_resiliencehubv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.failed_report_output
    import capo_resiliencehubv2.types.s3_report_output


class ReportOutputS3ReportOutputMember(TypedDict, closed=True):
    s3ReportOutput: "capo_resiliencehubv2.types.s3_report_output.S3ReportOutput"


class ReportOutputFailedReportOutputMember(TypedDict, closed=True):
    failedReportOutput: (
        "capo_resiliencehubv2.types.failed_report_output.FailedReportOutput"
    )


ReportOutput: TypeAlias = (
    ReportOutputS3ReportOutputMember
    | ReportOutputFailedReportOutputMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReportOutput:
    if data.get("s3ReportOutput") is not None:
        import capo_resiliencehubv2.types.s3_report_output

        return {
            "s3ReportOutput": capo_resiliencehubv2.types.s3_report_output._deserialize_json(
                data["s3ReportOutput"]
            )
        }
    elif data.get("failedReportOutput") is not None:
        import capo_resiliencehubv2.types.failed_report_output

        return {
            "failedReportOutput": capo_resiliencehubv2.types.failed_report_output._deserialize_json(
                data["failedReportOutput"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ReportOutput: no recognized variant key")
