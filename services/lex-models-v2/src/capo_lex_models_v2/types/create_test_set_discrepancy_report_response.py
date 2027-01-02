"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CreateTestSetDiscrepancyReportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.test_set_discrepancy_report_resource_target
    import capo_lex_models_v2.types.timestamp


class CreateTestSetDiscrepancyReportResponse(TypedDict, closed=True):
    test_set_discrepancy_report_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the test set discrepancy report to describe.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The creation date and time for the test set discrepancy report.</p>"""
    test_set_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The test set Id for the test set discrepancy report.</p>"""
    target: NotRequired[
        "capo_lex_models_v2.types.test_set_discrepancy_report_resource_target.TestSetDiscrepancyReportResourceTarget"
    ]
    """<p>The target bot for the test set discrepancy report.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTestSetDiscrepancyReportResponse:
    out: CreateTestSetDiscrepancyReportResponse = {}  # type: ignore[typeddict-item]
    if data.get("testSetDiscrepancyReportId") is not None:
        out["test_set_discrepancy_report_id"] = data["testSetDiscrepancyReportId"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("testSetId") is not None:
        out["test_set_id"] = data["testSetId"]
    if data.get("target") is not None:
        import capo_lex_models_v2.types.test_set_discrepancy_report_resource_target

        out["target"] = (
            capo_lex_models_v2.types.test_set_discrepancy_report_resource_target._deserialize_json(
                data["target"]
            )
        )
    return out
