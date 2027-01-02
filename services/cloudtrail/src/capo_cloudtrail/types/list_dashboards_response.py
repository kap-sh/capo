"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListDashboardsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.dashboards
    import capo_cloudtrail.types.pagination_token


class ListDashboardsResponse(TypedDict, closed=True):
    dashboards: NotRequired["capo_cloudtrail.types.dashboards.Dashboards"]
    """<p> Contains information about dashboards in the account, in the current Region that match the applied filters. </p>"""
    next_token: NotRequired["capo_cloudtrail.types.pagination_token.PaginationToken"]
    """<p> A token you can use to get the next page of dashboard results. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDashboardsResponse:
    out: ListDashboardsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Dashboards") is not None:
        import capo_cloudtrail.types.dashboards

        out["dashboards"] = capo_cloudtrail.types.dashboards._deserialize_aws_json_1_1(
            data["Dashboards"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
