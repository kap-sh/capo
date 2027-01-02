"""Generated from Smithy shape ``com.amazonaws.connect#ListAnalyticsDashboardsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_type
    import capo_connect.types.instance_id
    import capo_connect.types.max_result100
    import capo_connect.types.next_token


class ListAnalyticsDashboardsRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    type: NotRequired[
        "capo_connect.types.analytics_dashboard_type.AnalyticsDashboardType"
    ]
    """<p>The type of dashboards to list. Valid values: <code>CUSTOMER_MANAGED</code> | <code>AWS_MANAGED</code>.</p>"""
    max_results: NotRequired["capo_connect.types.max_result100.MaxResult100"]
    """<p>The maximum number of results to return per page.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAnalyticsDashboardsRequest) -> dict:
    out: dict = {}
    return out
