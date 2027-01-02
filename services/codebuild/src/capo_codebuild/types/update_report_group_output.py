"""Generated from Smithy shape ``com.amazonaws.codebuild#UpdateReportGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.report_group


class UpdateReportGroupOutput(TypedDict, closed=True):
    report_group: NotRequired["capo_codebuild.types.report_group.ReportGroup"]
    """<p> Information about the updated report group. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateReportGroupOutput:
    out: UpdateReportGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("reportGroup") is not None:
        import capo_codebuild.types.report_group

        out["report_group"] = (
            capo_codebuild.types.report_group._deserialize_aws_json_1_1(
                data["reportGroup"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateReportGroupOutput:
    out: UpdateReportGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("reportGroup") is not None:
        import capo_codebuild.types.report_group

        out["report_group"] = capo_codebuild.types.report_group._deserialize_cbor(
            data["reportGroup"]
        )
    return out
