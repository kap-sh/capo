"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeDashboardsQAConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.dashboards_qa_status
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DescribeDashboardsQAConfigurationResponse(TypedDict, closed=True):
    dashboards_qa_status: NotRequired[
        "capo_quicksight.types.dashboards_qa_status.DashboardsQAStatus"
    ]
    """<p>The status of dashboards QA configuration that you want described.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDashboardsQAConfigurationResponse:
    out: DescribeDashboardsQAConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("DashboardsQAStatus") is not None:
        import capo_quicksight.types.dashboards_qa_status

        out["dashboards_qa_status"] = (
            capo_quicksight.types.dashboards_qa_status._deserialize_json(
                data["DashboardsQAStatus"]
            )
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
