"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#RouteSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__boolean
    import capo_apigatewayv2.types.__double
    import capo_apigatewayv2.types.__integer
    import capo_apigatewayv2.types.logging_level


class RouteSettings(TypedDict, closed=True):
    data_trace_enabled: NotRequired["capo_apigatewayv2.types.__boolean.__boolean"]
    """<p>Specifies whether (true) or not (false) data trace logging is enabled for this route. This property affects the log entries pushed to Amazon CloudWatch Logs. Supported only for WebSocket APIs.</p>"""
    detailed_metrics_enabled: NotRequired["capo_apigatewayv2.types.__boolean.__boolean"]
    """<p>Specifies whether detailed metrics are enabled.</p>"""
    logging_level: NotRequired["capo_apigatewayv2.types.logging_level.LoggingLevel"]
    """<p>Specifies the logging level for this route: INFO, ERROR, or OFF. This property affects the log entries pushed to Amazon CloudWatch Logs. Supported only for WebSocket APIs.</p>"""
    throttling_burst_limit: NotRequired["capo_apigatewayv2.types.__integer.__integer"]
    """<p>Specifies the throttling burst limit.</p>"""
    throttling_rate_limit: NotRequired["capo_apigatewayv2.types.__double.__double"]
    """<p>Specifies the throttling rate limit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RouteSettings) -> dict:
    out: dict = {}
    if "data_trace_enabled" in value:
        out["dataTraceEnabled"] = value["data_trace_enabled"]
    if "detailed_metrics_enabled" in value:
        out["detailedMetricsEnabled"] = value["detailed_metrics_enabled"]
    if "logging_level" in value:
        import capo_apigatewayv2.types.logging_level

        out["loggingLevel"] = capo_apigatewayv2.types.logging_level._serialize_json(
            value["logging_level"]
        )
    if "throttling_burst_limit" in value:
        out["throttlingBurstLimit"] = value["throttling_burst_limit"]
    if "throttling_rate_limit" in value:
        out["throttlingRateLimit"] = (
            "NaN"
            if value["throttling_rate_limit"] != value["throttling_rate_limit"]
            else "Infinity"
            if value["throttling_rate_limit"] == float("inf")
            else "-Infinity"
            if value["throttling_rate_limit"] == float("-inf")
            else value["throttling_rate_limit"]
        )
    return out


def _deserialize_json(data: dict) -> RouteSettings:
    out: RouteSettings = {}  # type: ignore[typeddict-item]
    if data.get("dataTraceEnabled") is not None:
        out["data_trace_enabled"] = data["dataTraceEnabled"]
    if data.get("detailedMetricsEnabled") is not None:
        out["detailed_metrics_enabled"] = data["detailedMetricsEnabled"]
    if data.get("loggingLevel") is not None:
        import capo_apigatewayv2.types.logging_level

        out["logging_level"] = capo_apigatewayv2.types.logging_level._deserialize_json(
            data["loggingLevel"]
        )
    if data.get("throttlingBurstLimit") is not None:
        out["throttling_burst_limit"] = data["throttlingBurstLimit"]
    if data.get("throttlingRateLimit") is not None:
        out["throttling_rate_limit"] = float(data["throttlingRateLimit"])
    return out
