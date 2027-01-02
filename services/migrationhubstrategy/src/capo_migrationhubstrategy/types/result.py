"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#Result``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.analysis_status_union
    import capo_migrationhubstrategy.types.analysis_type
    import capo_migrationhubstrategy.types.antipattern_report_result_list
    import capo_migrationhubstrategy.types.status_message


class Result(TypedDict, closed=True):
    analysis_type: NotRequired[
        "capo_migrationhubstrategy.types.analysis_type.AnalysisType"
    ]
    """<p>The error in server analysis.</p>"""
    analysis_status: NotRequired[
        "capo_migrationhubstrategy.types.analysis_status_union.AnalysisStatusUnion"
    ]
    """<p>The error in server analysis.</p>"""
    status_message: NotRequired[
        "capo_migrationhubstrategy.types.status_message.StatusMessage"
    ]
    """<p>The error in server analysis.</p>"""
    antipattern_report_result_list: NotRequired[
        "capo_migrationhubstrategy.types.antipattern_report_result_list.AntipatternReportResultList"
    ]
    """<p>The error in server analysis.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Result:
    out: Result = {}  # type: ignore[typeddict-item]
    if data.get("analysisType") is not None:
        out["analysis_type"] = data["analysisType"]
    if data.get("analysisStatus") is not None:
        import capo_migrationhubstrategy.types.analysis_status_union

        out["analysis_status"] = (
            capo_migrationhubstrategy.types.analysis_status_union._deserialize_json(
                data["analysisStatus"]
            )
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("antipatternReportResultList") is not None:
        import capo_migrationhubstrategy.types.antipattern_report_result_list

        out["antipattern_report_result_list"] = (
            capo_migrationhubstrategy.types.antipattern_report_result_list._deserialize_json(
                data["antipatternReportResultList"]
            )
        )
    return out
