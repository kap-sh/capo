"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#ReservationCoverageQuery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_bcm_dashboards.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.date_time_range
    import capo_bcm_dashboards.types.expression
    import capo_bcm_dashboards.types.granularity
    import capo_bcm_dashboards.types.group_definitions
    import capo_bcm_dashboards.types.metric_names


class ReservationCoverageQuery(TypedDict, closed=True):
    time_range: "capo_bcm_dashboards.types.date_time_range.DateTimeRange"
    group_by: NotRequired[
        "capo_bcm_dashboards.types.group_definitions.GroupDefinitions"
    ]
    """<p>Specifies how to group the Reserved Instance coverage data, such as by service, Region, or instance type.</p>"""
    granularity: NotRequired["capo_bcm_dashboards.types.granularity.Granularity"]
    """<p>The time granularity of the retrieved data: <code>HOURLY</code>, <code>DAILY</code>, or <code>MONTHLY</code>.</p>"""
    filter: NotRequired["capo_bcm_dashboards.types.expression.Expression"]
    metrics: NotRequired["capo_bcm_dashboards.types.metric_names.MetricNames"]
    """<p>The coverage metrics to include in the results.</p> <note> <p>Valid values for ReservationCoverageQuery metrics are <code>Hour</code>, <code>Unit</code>, and <code>Cost</code>.</p> </note>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReservationCoverageQuery) -> dict:
    out: dict = {}
    import capo_bcm_dashboards.types.date_time_range

    out["timeRange"] = (
        capo_bcm_dashboards.types.date_time_range._serialize_aws_json_1_0(
            value["time_range"]
        )
    )
    if "group_by" in value:
        import capo_bcm_dashboards.types.group_definitions

        out["groupBy"] = (
            capo_bcm_dashboards.types.group_definitions._serialize_aws_json_1_0(
                value["group_by"]
            )
        )
    if "granularity" in value:
        import capo_bcm_dashboards.types.granularity

        out["granularity"] = (
            capo_bcm_dashboards.types.granularity._serialize_aws_json_1_0(
                value["granularity"]
            )
        )
    if "filter" in value:
        import capo_bcm_dashboards.types.expression

        out["filter"] = capo_bcm_dashboards.types.expression._serialize_aws_json_1_0(
            value["filter"]
        )
    if "metrics" in value:
        import capo_bcm_dashboards.types.metric_names

        out["metrics"] = capo_bcm_dashboards.types.metric_names._serialize_aws_json_1_0(
            value["metrics"]
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> ReservationCoverageQuery:
    out: ReservationCoverageQuery = {}  # type: ignore[typeddict-item]
    if data.get("timeRange") is not None:
        import capo_bcm_dashboards.types.date_time_range

        out["time_range"] = (
            capo_bcm_dashboards.types.date_time_range._deserialize_aws_json_1_0(
                data["timeRange"]
            )
        )
    else:
        raise DeserializationError("ReservationCoverageQuery.time_range required")
    if data.get("groupBy") is not None:
        import capo_bcm_dashboards.types.group_definitions

        out["group_by"] = (
            capo_bcm_dashboards.types.group_definitions._deserialize_aws_json_1_0(
                data["groupBy"]
            )
        )
    if data.get("granularity") is not None:
        import capo_bcm_dashboards.types.granularity

        out["granularity"] = (
            capo_bcm_dashboards.types.granularity._deserialize_aws_json_1_0(
                data["granularity"]
            )
        )
    if data.get("filter") is not None:
        import capo_bcm_dashboards.types.expression

        out["filter"] = capo_bcm_dashboards.types.expression._deserialize_aws_json_1_0(
            data["filter"]
        )
    if data.get("metrics") is not None:
        import capo_bcm_dashboards.types.metric_names

        out["metrics"] = (
            capo_bcm_dashboards.types.metric_names._deserialize_aws_json_1_0(
                data["metrics"]
            )
        )
    return out
