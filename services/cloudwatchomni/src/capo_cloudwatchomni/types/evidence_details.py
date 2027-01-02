"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#EvidenceDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.log_evidence_details
    import capo_cloudwatchomni.types.metric_evidence_details
    import capo_cloudwatchomni.types.trace_evidence_details


class EvidenceDetailsLogMember(TypedDict, closed=True):
    log: "capo_cloudwatchomni.types.log_evidence_details.LogEvidenceDetails"


class EvidenceDetailsMetricMember(TypedDict, closed=True):
    metric: "capo_cloudwatchomni.types.metric_evidence_details.MetricEvidenceDetails"


class EvidenceDetailsTraceMember(TypedDict, closed=True):
    trace: "capo_cloudwatchomni.types.trace_evidence_details.TraceEvidenceDetails"


EvidenceDetails: TypeAlias = (
    EvidenceDetailsLogMember
    | EvidenceDetailsMetricMember
    | EvidenceDetailsTraceMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EvidenceDetails:
    if data.get("log") is not None:
        import capo_cloudwatchomni.types.log_evidence_details

        return {
            "log": capo_cloudwatchomni.types.log_evidence_details._deserialize_cbor(
                data["log"]
            )
        }
    elif data.get("metric") is not None:
        import capo_cloudwatchomni.types.metric_evidence_details

        return {
            "metric": capo_cloudwatchomni.types.metric_evidence_details._deserialize_cbor(
                data["metric"]
            )
        }
    elif data.get("trace") is not None:
        import capo_cloudwatchomni.types.trace_evidence_details

        return {
            "trace": capo_cloudwatchomni.types.trace_evidence_details._deserialize_cbor(
                data["trace"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EvidenceDetails: no recognized variant key")


def _redact_sensitive(value: EvidenceDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "log" in value:
        out["log"] = "*** Sensitive Data Redacted ***"
    if "metric" in value:
        out["metric"] = "*** Sensitive Data Redacted ***"
    if "trace" in value:
        out["trace"] = "*** Sensitive Data Redacted ***"
    return out
