"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#ListFindingsMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguru_security.types.findings_metric_list
    import capo_codeguru_security.types.next_token


class ListFindingsMetricsResponse(TypedDict, closed=True):
    findings_metrics: NotRequired[
        "capo_codeguru_security.types.findings_metric_list.FindingsMetricList"
    ]
    """<p>A list of <code>AccountFindingsMetric</code> objects retrieved from the specified time interval.</p>"""
    next_token: NotRequired["capo_codeguru_security.types.next_token.NextToken"]
    """<p>A pagination token. You can use this in future calls to <code>ListFindingMetrics</code> to continue listing results after the current page. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFindingsMetricsResponse:
    out: ListFindingsMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("findingsMetrics") is not None:
        import capo_codeguru_security.types.findings_metric_list

        out["findings_metrics"] = (
            capo_codeguru_security.types.findings_metric_list._deserialize_json(
                data["findingsMetrics"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
