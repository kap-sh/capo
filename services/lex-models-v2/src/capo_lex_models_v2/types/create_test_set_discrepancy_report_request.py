"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#CreateTestSetDiscrepancyReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.test_set_discrepancy_report_resource_target


class CreateTestSetDiscrepancyReportRequest(TypedDict, closed=True):
    test_set_id: "capo_lex_models_v2.types.id.Id"
    """<p>The test set Id for the test set discrepancy report.</p>"""
    target: "capo_lex_models_v2.types.test_set_discrepancy_report_resource_target.TestSetDiscrepancyReportResourceTarget"
    """<p>The target bot for the test set discrepancy report.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTestSetDiscrepancyReportRequest) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.test_set_discrepancy_report_resource_target

    out["target"] = (
        capo_lex_models_v2.types.test_set_discrepancy_report_resource_target._serialize_json(
            value["target"]
        )
    )
    return out
