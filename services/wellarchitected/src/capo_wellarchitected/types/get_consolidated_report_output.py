"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetConsolidatedReportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.base64_string
    import capo_wellarchitected.types.consolidated_report_metrics
    import capo_wellarchitected.types.next_token


class GetConsolidatedReportOutput(TypedDict, closed=True):
    metrics: NotRequired[
        "capo_wellarchitected.types.consolidated_report_metrics.ConsolidatedReportMetrics"
    ]
    """<p>The metrics that make up the consolidated report.</p> <p>Only returned when <code>JSON</code> format is requested.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    base64_string: NotRequired["capo_wellarchitected.types.base64_string.Base64String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConsolidatedReportOutput:
    out: GetConsolidatedReportOutput = {}  # type: ignore[typeddict-item]
    if data.get("Metrics") is not None:
        import capo_wellarchitected.types.consolidated_report_metrics

        out["metrics"] = (
            capo_wellarchitected.types.consolidated_report_metrics._deserialize_json(
                data["Metrics"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Base64String") is not None:
        out["base64_string"] = data["Base64String"]
    return out
