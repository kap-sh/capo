"""Generated from Smithy shape ``com.amazonaws.cleanrooms#StartAnalysisLogExportInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_log_export_result_configuration
    import capo_cleanrooms.types.log_export_analysis_type
    import capo_cleanrooms.types.membership_identifier
    import capo_cleanrooms.types.uuid


class StartAnalysisLogExportInput(TypedDict, closed=True):
    membership_identifier: (
        "capo_cleanrooms.types.membership_identifier.MembershipIdentifier"
    )
    """<p>A unique identifier for the membership to export the analysis logs for. Currently accepts a membership ID.</p>"""
    analysis_id: "capo_cleanrooms.types.uuid.UUID"
    """<p>The unique identifier of the protected query that you want to export the analysis logs for.</p>"""
    analysis_type: (
        "capo_cleanrooms.types.log_export_analysis_type.LogExportAnalysisType"
    )
    """<p>The type of analysis that the logs are exported for. Currently, only <code>PROTECTED_QUERY</code> is supported.</p>"""
    result_configuration: "capo_cleanrooms.types.analysis_log_export_result_configuration.AnalysisLogExportResultConfiguration"
    """<p>The details needed to write the exported analysis logs.</p> <p>You don't need to create an IAM role for log export. Clean Rooms writes the exported logs using your own identity, so Clean Rooms writes the exported logs only where your existing permissions allow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartAnalysisLogExportInput) -> dict:
    out: dict = {}
    out["analysisId"] = value["analysis_id"]
    import capo_cleanrooms.types.log_export_analysis_type

    out["analysisType"] = (
        capo_cleanrooms.types.log_export_analysis_type._serialize_json(
            value["analysis_type"]
        )
    )
    import capo_cleanrooms.types.analysis_log_export_result_configuration

    out["resultConfiguration"] = (
        capo_cleanrooms.types.analysis_log_export_result_configuration._serialize_json(
            value["result_configuration"]
        )
    )
    return out
