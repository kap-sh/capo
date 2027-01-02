"""Generated from Smithy shape ``com.amazonaws.pi#AnalysisReportSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pi.types.analysis_status
    import capo_pi.types.iso_timestamp
    import capo_pi.types.string
    import capo_pi.types.tag_list


class AnalysisReportSummary(TypedDict, closed=True):
    analysis_report_id: NotRequired["capo_pi.types.string.String"]
    """<p>The name of the analysis report.</p>"""
    create_time: NotRequired["capo_pi.types.iso_timestamp.ISOTimestamp"]
    """<p>The time you created the analysis report.</p>"""
    start_time: NotRequired["capo_pi.types.iso_timestamp.ISOTimestamp"]
    """<p>The start time of the analysis in the report.</p>"""
    end_time: NotRequired["capo_pi.types.iso_timestamp.ISOTimestamp"]
    """<p>The end time of the analysis in the report.</p>"""
    status: NotRequired["capo_pi.types.analysis_status.AnalysisStatus"]
    """<p>The status of the analysis report.</p>"""
    tags: NotRequired["capo_pi.types.tag_list.TagList"]
    """<p>List of all the tags added to the analysis report.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AnalysisReportSummary:
    out: AnalysisReportSummary = {}  # type: ignore[typeddict-item]
    if data.get("AnalysisReportId") is not None:
        out["analysis_report_id"] = data["AnalysisReportId"]
    if data.get("CreateTime") is not None:
        import capo_pi.types.iso_timestamp

        out["create_time"] = capo_pi.types.iso_timestamp._deserialize_aws_json_1_1(
            data["CreateTime"]
        )
    if data.get("StartTime") is not None:
        import capo_pi.types.iso_timestamp

        out["start_time"] = capo_pi.types.iso_timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_pi.types.iso_timestamp

        out["end_time"] = capo_pi.types.iso_timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("Status") is not None:
        import capo_pi.types.analysis_status

        out["status"] = capo_pi.types.analysis_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Tags") is not None:
        import capo_pi.types.tag_list

        out["tags"] = capo_pi.types.tag_list._deserialize_aws_json_1_1(data["Tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AnalysisReportSummary:
    out: AnalysisReportSummary = {}  # type: ignore[typeddict-item]
    if data.get("AnalysisReportId") is not None:
        out["analysis_report_id"] = data["AnalysisReportId"]
    if data.get("CreateTime") is not None:
        import capo_pi.types.iso_timestamp

        out["create_time"] = capo_pi.types.iso_timestamp._deserialize_cbor(
            data["CreateTime"]
        )
    if data.get("StartTime") is not None:
        import capo_pi.types.iso_timestamp

        out["start_time"] = capo_pi.types.iso_timestamp._deserialize_cbor(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_pi.types.iso_timestamp

        out["end_time"] = capo_pi.types.iso_timestamp._deserialize_cbor(data["EndTime"])
    if data.get("Status") is not None:
        import capo_pi.types.analysis_status

        out["status"] = capo_pi.types.analysis_status._deserialize_cbor(data["Status"])
    if data.get("Tags") is not None:
        import capo_pi.types.tag_list

        out["tags"] = capo_pi.types.tag_list._deserialize_cbor(data["Tags"])
    return out
