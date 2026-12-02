"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RunTraceStats``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.trace_attribute_stats_list
    import capo_cloudwatchomni.types.trace_metric_stats_list
    import capo_cloudwatchomni.types.trace_stats_status
    import capo_cloudwatchomni.types.trace_stats_status_reason


class RunTraceStats(TypedDict, closed=True):
    status: "capo_cloudwatchomni.types.trace_stats_status.TraceStatsStatus"
    """The status of the stats. PENDING from the end of the run until they are computed, usually a minute or two and up to about 15 minutes while the run's spans are still arriving."""
    status_reason: NotRequired[
        "capo_cloudwatchomni.types.trace_stats_status_reason.TraceStatsStatusReason"
    ]
    """Why the stats are UNAVAILABLE. Absent otherwise."""
    cases_read: NotRequired["int"]
    """The number of cases with a traced turn that were read. All such cases, up to 1,000; beyond that, the 1,000 whose caseId has the smallest SHA-256 hash, or fewer when their turns exceed 10,000 traces."""
    sampled: NotRequired["bool"]
    """Whether the run had more cases with a traced turn than casesRead."""
    cases_with_spans: NotRequired["int"]
    """The number of cases read that had at least one of the agent's spans. Every value in attributes and metrics is computed over these cases."""
    attributes: NotRequired[
        "capo_cloudwatchomni.types.trace_attribute_stats_list.TraceAttributeStatsList"
    ]
    """The values each span attribute took across the cases with spans, up to 20 attributes."""
    metrics: NotRequired[
        "capo_cloudwatchomni.types.trace_metric_stats_list.TraceMetricStatsList"
    ]
    """Per-case metrics, with their statistics across the cases with spans, up to 20 metrics."""
    computed_at: NotRequired["datetime.datetime"]
    """The time when the stats were computed."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RunTraceStats) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.trace_stats_status

    out["status"] = capo_cloudwatchomni.types.trace_stats_status.serialize_cbor(
        value["status"]
    )
    if "status_reason" in value:
        import capo_cloudwatchomni.types.trace_stats_status_reason

        out["statusReason"] = (
            capo_cloudwatchomni.types.trace_stats_status_reason.serialize_cbor(
                value["status_reason"]
            )
        )
    if "cases_read" in value:
        out["casesRead"] = value["cases_read"]
    if "sampled" in value:
        out["sampled"] = value["sampled"]
    if "cases_with_spans" in value:
        out["casesWithSpans"] = value["cases_with_spans"]
    if "attributes" in value:
        import capo_cloudwatchomni.types.trace_attribute_stats_list

        out["attributes"] = (
            capo_cloudwatchomni.types.trace_attribute_stats_list.serialize_cbor(
                value["attributes"]
            )
        )
    if "metrics" in value:
        import capo_cloudwatchomni.types.trace_metric_stats_list

        out["metrics"] = (
            capo_cloudwatchomni.types.trace_metric_stats_list.serialize_cbor(
                value["metrics"]
            )
        )
    if "computed_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["computedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["computed_at"]
        )
    return out


def deserialize_cbor(data: dict) -> RunTraceStats:
    out: RunTraceStats = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_cloudwatchomni.types.trace_stats_status

        out["status"] = capo_cloudwatchomni.types.trace_stats_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_cloudwatchomni.types.trace_stats_status.TraceStatsStatus", ""
        )
    if data.get("statusReason") is not None:
        import capo_cloudwatchomni.types.trace_stats_status_reason

        out["status_reason"] = (
            capo_cloudwatchomni.types.trace_stats_status_reason.deserialize_cbor(
                data["statusReason"]
            )
        )
    if data.get("casesRead") is not None:
        out["cases_read"] = data["casesRead"]
    if data.get("sampled") is not None:
        out["sampled"] = data["sampled"]
    if data.get("casesWithSpans") is not None:
        out["cases_with_spans"] = data["casesWithSpans"]
    if data.get("attributes") is not None:
        import capo_cloudwatchomni.types.trace_attribute_stats_list

        out["attributes"] = (
            capo_cloudwatchomni.types.trace_attribute_stats_list.deserialize_cbor(
                data["attributes"]
            )
        )
    if data.get("metrics") is not None:
        import capo_cloudwatchomni.types.trace_metric_stats_list

        out["metrics"] = (
            capo_cloudwatchomni.types.trace_metric_stats_list.deserialize_cbor(
                data["metrics"]
            )
        )
    if data.get("computedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["computed_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["computedAt"]
            )
        )
    return out
