"""Generated from Smithy shape ``com.amazonaws.connect#DescribeAnalyticsDashboardResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_definition


class DescribeAnalyticsDashboardResponse(TypedDict, closed=True):
    dashboard: (
        "capo_connect.types.analytics_dashboard_definition.AnalyticsDashboardDefinition"
    )
    """<p>The definition of the dashboard.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAnalyticsDashboardResponse) -> dict:
    out: dict = {}
    import capo_connect.types.analytics_dashboard_definition

    out["Dashboard"] = capo_connect.types.analytics_dashboard_definition.serialize_json(
        value["dashboard"]
    )
    return out


def deserialize_json(data: dict) -> DescribeAnalyticsDashboardResponse:
    out: DescribeAnalyticsDashboardResponse = {}  # type: ignore[typeddict-item]
    if data.get("Dashboard") is not None:
        import capo_connect.types.analytics_dashboard_definition

        out["dashboard"] = (
            capo_connect.types.analytics_dashboard_definition.deserialize_json(
                data["Dashboard"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeAnalyticsDashboardResponse.dashboard required"
        )
    return out
