"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ErrorReportLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.s3_report_location


class ErrorReportLocation(TypedDict, closed=True):
    s3_report_location: NotRequired[
        "capo_timestream_query.types.s3_report_location.S3ReportLocation"
    ]
    """<p>The S3 location where error reports are written.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ErrorReportLocation:
    out: ErrorReportLocation = {}  # type: ignore[typeddict-item]
    if data.get("S3ReportLocation") is not None:
        import capo_timestream_query.types.s3_report_location

        out["s3_report_location"] = (
            capo_timestream_query.types.s3_report_location._deserialize_aws_json_1_0(
                data["S3ReportLocation"]
            )
        )
    return out
