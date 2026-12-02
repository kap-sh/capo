"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseTurn``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_text
    import capo_cloudwatchomni.types.experiment_trace_id
    import capo_cloudwatchomni.types.truncated_field_list


class CaseTurn(TypedDict, closed=True):
    trace_id: NotRequired[
        "capo_cloudwatchomni.types.experiment_trace_id.ExperimentTraceId"
    ]
    """The trace ID of the turn. Required on every turn of a COMPLETED case. A case that didn't complete may end in turns without a trace ID, such as turns that weren't run; every turn before them must have one."""
    input: NotRequired["capo_cloudwatchomni.types.case_text.CaseText"]
    """The input sent to the target for the turn. Truncated above 16 KB (UTF-8) in the case record, and then listed in truncated."""
    output: NotRequired["capo_cloudwatchomni.types.case_text.CaseText"]
    """The target's response to the turn. Truncated above 16 KB (UTF-8) in the case record."""
    truncated: NotRequired[
        "capo_cloudwatchomni.types.truncated_field_list.TruncatedFieldList"
    ]
    """The fields that were truncated. List the fields shortened before sending; the service adds the fields it truncates."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseTurn) -> dict:
    out: dict = {}
    if "trace_id" in value:
        out["traceId"] = value["trace_id"]
    if "input" in value:
        out["input"] = value["input"]
    if "output" in value:
        out["output"] = value["output"]
    if "truncated" in value:
        import capo_cloudwatchomni.types.truncated_field_list

        out["truncated"] = (
            capo_cloudwatchomni.types.truncated_field_list.serialize_cbor(
                value["truncated"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> CaseTurn:
    out: CaseTurn = {}  # type: ignore[typeddict-item]
    if data.get("traceId") is not None:
        out["trace_id"] = data["traceId"]
    if data.get("input") is not None:
        out["input"] = data["input"]
    if data.get("output") is not None:
        out["output"] = data["output"]
    if data.get("truncated") is not None:
        import capo_cloudwatchomni.types.truncated_field_list

        out["truncated"] = (
            capo_cloudwatchomni.types.truncated_field_list.deserialize_cbor(
                data["truncated"]
            )
        )
    return out


def redact_sensitive(value: CaseTurn) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "input" in value:
        out["input"] = "*** Sensitive Data Redacted ***"
    if "output" in value:
        out["output"] = "*** Sensitive Data Redacted ***"
    return out
