"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ConverseStreamMetadataEvent``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_runtime._protocol.eventstream import Message
from capo_bedrock_runtime.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.converse_stream_metrics
    import capo_bedrock_runtime.types.converse_stream_trace
    import capo_bedrock_runtime.types.performance_configuration
    import capo_bedrock_runtime.types.service_tier
    import capo_bedrock_runtime.types.token_usage


class ConverseStreamMetadataEvent(TypedDict, closed=True):
    usage: "capo_bedrock_runtime.types.token_usage.TokenUsage"
    """<p>Usage information for the conversation stream event.</p>"""
    metrics: "capo_bedrock_runtime.types.converse_stream_metrics.ConverseStreamMetrics"
    """<p>The metrics for the conversation stream metadata event.</p>"""
    trace: NotRequired[
        "capo_bedrock_runtime.types.converse_stream_trace.ConverseStreamTrace"
    ]
    """<p>The trace object in the response from <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html">ConverseStream</a> that contains information about the guardrail behavior.</p>"""
    performance_config: NotRequired[
        "capo_bedrock_runtime.types.performance_configuration.PerformanceConfiguration"
    ]
    """<p>Model performance configuration metadata for the conversation stream event.</p>"""
    service_tier: NotRequired["capo_bedrock_runtime.types.service_tier.ServiceTier"]
    """<p>Specifies the processing tier configuration used for serving the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConverseStreamMetadataEvent:
    out: ConverseStreamMetadataEvent = {}  # type: ignore[typeddict-item]
    if data.get("usage") is not None:
        import capo_bedrock_runtime.types.token_usage

        out["usage"] = capo_bedrock_runtime.types.token_usage._deserialize_json(
            data["usage"]
        )
    else:
        raise DeserializationError("ConverseStreamMetadataEvent.usage required")
    if data.get("metrics") is not None:
        import capo_bedrock_runtime.types.converse_stream_metrics

        out["metrics"] = (
            capo_bedrock_runtime.types.converse_stream_metrics._deserialize_json(
                data["metrics"]
            )
        )
    else:
        raise DeserializationError("ConverseStreamMetadataEvent.metrics required")
    if data.get("trace") is not None:
        import capo_bedrock_runtime.types.converse_stream_trace

        out["trace"] = (
            capo_bedrock_runtime.types.converse_stream_trace._deserialize_json(
                data["trace"]
            )
        )
    if data.get("performanceConfig") is not None:
        import capo_bedrock_runtime.types.performance_configuration

        out["performance_config"] = (
            capo_bedrock_runtime.types.performance_configuration._deserialize_json(
                data["performanceConfig"]
            )
        )
    if data.get("serviceTier") is not None:
        import capo_bedrock_runtime.types.service_tier

        out["service_tier"] = capo_bedrock_runtime.types.service_tier._deserialize_json(
            data["serviceTier"]
        )
    return out


def _deserialize_event_json(message: Message) -> ConverseStreamMetadataEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ConverseStreamMetadataEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out


def _redact_sensitive(value: ConverseStreamMetadataEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "trace" in value:
        import capo_bedrock_runtime.types.converse_stream_trace

        out["trace"] = (
            capo_bedrock_runtime.types.converse_stream_trace._redact_sensitive(
                value["trace"]
            )
        )
    return out
