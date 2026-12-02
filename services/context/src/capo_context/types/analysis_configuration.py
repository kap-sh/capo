"""Generated from Smithy shape ``com.amazonaws.context#AnalysisConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.emit_trace


class AnalysisConfiguration(TypedDict, closed=True):
    emit_trace: NotRequired["capo_context.types.emit_trace.EmitTrace"]
    """<p>Specifies whether AWS Context stores this call's agent trace for asynchronous analysis. Absent means ENABLED. A trace is stored only when the agent context's traceAnalysisConfig also has status and includeContextAgentTraces ENABLED.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AnalysisConfiguration) -> dict:
    out: dict = {}
    if "emit_trace" in value:
        import capo_context.types.emit_trace

        out["emitTrace"] = capo_context.types.emit_trace.serialize_cbor(
            value["emit_trace"]
        )
    return out


def deserialize_cbor(data: dict) -> AnalysisConfiguration:
    out: AnalysisConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("emitTrace") is not None:
        import capo_context.types.emit_trace

        out["emit_trace"] = capo_context.types.emit_trace.deserialize_cbor(
            data["emitTrace"]
        )
    return out
