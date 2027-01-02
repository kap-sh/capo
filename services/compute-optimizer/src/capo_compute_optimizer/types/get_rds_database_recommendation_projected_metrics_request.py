"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#GetRDSDatabaseRecommendationProjectedMetricsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.metric_statistic
    import capo_compute_optimizer.types.period
    import capo_compute_optimizer.types.recommendation_preferences
    import capo_compute_optimizer.types.resource_arn
    import capo_compute_optimizer.types.timestamp


class GetRDSDatabaseRecommendationProjectedMetricsRequest(TypedDict, closed=True):
    resource_arn: "capo_compute_optimizer.types.resource_arn.ResourceArn"
    """<p> The ARN that identifies the Amazon Aurora or RDS database. </p> <p> The following is the format of the ARN: </p> <p> <code>arn:aws:rds:{region}:{accountId}:db:{resourceName}</code> </p>"""
    stat: "capo_compute_optimizer.types.metric_statistic.MetricStatistic"
    """<p> The statistic of the projected metrics. </p>"""
    period: "capo_compute_optimizer.types.period.Period"
    """<p> The granularity, in seconds, of the projected metrics data points. </p>"""
    start_time: "capo_compute_optimizer.types.timestamp.Timestamp"
    """<p> The timestamp of the first projected metrics data point to return. </p>"""
    end_time: "capo_compute_optimizer.types.timestamp.Timestamp"
    """<p> The timestamp of the last projected metrics data point to return. </p>"""
    recommendation_preferences: NotRequired[
        "capo_compute_optimizer.types.recommendation_preferences.RecommendationPreferences"
    ]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: GetRDSDatabaseRecommendationProjectedMetricsRequest,
) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_compute_optimizer.types.metric_statistic

    out["stat"] = capo_compute_optimizer.types.metric_statistic._serialize_aws_json_1_0(
        value["stat"]
    )
    out["period"] = value["period"]
    import capo_compute_optimizer.types.timestamp

    out["startTime"] = capo_compute_optimizer.types.timestamp._serialize_aws_json_1_0(
        value["start_time"]
    )
    import capo_compute_optimizer.types.timestamp

    out["endTime"] = capo_compute_optimizer.types.timestamp._serialize_aws_json_1_0(
        value["end_time"]
    )
    if "recommendation_preferences" in value:
        import capo_compute_optimizer.types.recommendation_preferences

        out["recommendationPreferences"] = (
            capo_compute_optimizer.types.recommendation_preferences._serialize_aws_json_1_0(
                value["recommendation_preferences"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetRDSDatabaseRecommendationProjectedMetricsRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_compute_optimizer.types.metric_statistic

    out["stat"] = capo_compute_optimizer.types.metric_statistic._serialize_cbor(
        value["stat"]
    )
    out["period"] = value["period"]
    import capo_compute_optimizer.types.timestamp

    out["startTime"] = capo_compute_optimizer.types.timestamp._serialize_cbor(
        value["start_time"]
    )
    import capo_compute_optimizer.types.timestamp

    out["endTime"] = capo_compute_optimizer.types.timestamp._serialize_cbor(
        value["end_time"]
    )
    if "recommendation_preferences" in value:
        import capo_compute_optimizer.types.recommendation_preferences

        out["recommendationPreferences"] = (
            capo_compute_optimizer.types.recommendation_preferences._serialize_cbor(
                value["recommendation_preferences"]
            )
        )
    return out
