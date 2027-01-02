"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#ReportOutput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_arc_region_switch.errors import DeserializationError
from capo_arc_region_switch.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_arc_region_switch.types.failed_report_output
    import capo_arc_region_switch.types.s3_report_output


class ReportOutputS3ReportOutputMember(TypedDict, closed=True):
    s3ReportOutput: "capo_arc_region_switch.types.s3_report_output.S3ReportOutput"


class ReportOutputFailedReportOutputMember(TypedDict, closed=True):
    failedReportOutput: (
        "capo_arc_region_switch.types.failed_report_output.FailedReportOutput"
    )


ReportOutput: TypeAlias = (
    ReportOutputS3ReportOutputMember
    | ReportOutputFailedReportOutputMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ReportOutput:
    if data.get("s3ReportOutput") is not None:
        import capo_arc_region_switch.types.s3_report_output

        return {
            "s3ReportOutput": capo_arc_region_switch.types.s3_report_output._deserialize_aws_json_1_0(
                data["s3ReportOutput"]
            )
        }
    elif data.get("failedReportOutput") is not None:
        import capo_arc_region_switch.types.failed_report_output

        return {
            "failedReportOutput": capo_arc_region_switch.types.failed_report_output._deserialize_aws_json_1_0(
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


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ReportOutput:
    if data.get("s3ReportOutput") is not None:
        import capo_arc_region_switch.types.s3_report_output

        return {
            "s3ReportOutput": capo_arc_region_switch.types.s3_report_output._deserialize_cbor(
                data["s3ReportOutput"]
            )
        }
    elif data.get("failedReportOutput") is not None:
        import capo_arc_region_switch.types.failed_report_output

        return {
            "failedReportOutput": capo_arc_region_switch.types.failed_report_output._deserialize_cbor(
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
