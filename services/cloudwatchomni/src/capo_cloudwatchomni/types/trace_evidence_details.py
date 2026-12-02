"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TraceEvidenceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.tool_name_list


class TraceEvidenceDetails(TypedDict, closed=True):
    error_count: NotRequired["int"]
    """Failed calls in this window — the exact numerator behind an error-rate measurement. Kept rather than derived because reconstructing it from a rounded rate loses precision at high call volumes."""
    alarmed_tools: NotRequired["capo_cloudwatchomni.types.tool_name_list.ToolNameList"]
    """Tools that also crossed their own threshold in this window. See topContributors for what accounted for the excess."""
    alarmed_tools_omitted: NotRequired["int"]
    """Tools that also alarmed beyond those listed in alarmedTools."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TraceEvidenceDetails) -> dict:
    out: dict = {}
    if "error_count" in value:
        out["errorCount"] = value["error_count"]
    if "alarmed_tools" in value:
        import capo_cloudwatchomni.types.tool_name_list

        out["alarmedTools"] = capo_cloudwatchomni.types.tool_name_list.serialize_cbor(
            value["alarmed_tools"]
        )
    if "alarmed_tools_omitted" in value:
        out["alarmedToolsOmitted"] = value["alarmed_tools_omitted"]
    return out


def deserialize_cbor(data: dict) -> TraceEvidenceDetails:
    out: TraceEvidenceDetails = {}  # type: ignore[typeddict-item]
    if data.get("errorCount") is not None:
        out["error_count"] = data["errorCount"]
    if data.get("alarmedTools") is not None:
        import capo_cloudwatchomni.types.tool_name_list

        out["alarmed_tools"] = (
            capo_cloudwatchomni.types.tool_name_list.deserialize_cbor(
                data["alarmedTools"]
            )
        )
    if data.get("alarmedToolsOmitted") is not None:
        out["alarmed_tools_omitted"] = data["alarmedToolsOmitted"]
    return out
