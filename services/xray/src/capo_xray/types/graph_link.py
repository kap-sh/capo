"""Generated from Smithy shape ``com.amazonaws.xray#GraphLink``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.string
    import capo_xray.types.trace_id_list


class GraphLink(TypedDict, closed=True):
    reference_type: NotRequired["capo_xray.types.string.String"]
    """<p> Relationship of a trace to the corresponding service. </p>"""
    source_trace_id: NotRequired["capo_xray.types.string.String"]
    """<p> Source trace of a link relationship. </p>"""
    destination_trace_ids: NotRequired["capo_xray.types.trace_id_list.TraceIdList"]
    """<p> Destination traces of a link relationship. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GraphLink:
    out: GraphLink = {}  # type: ignore[typeddict-item]
    if data.get("ReferenceType") is not None:
        out["reference_type"] = data["ReferenceType"]
    if data.get("SourceTraceId") is not None:
        out["source_trace_id"] = data["SourceTraceId"]
    if data.get("DestinationTraceIds") is not None:
        import capo_xray.types.trace_id_list

        out["destination_trace_ids"] = capo_xray.types.trace_id_list._deserialize_json(
            data["DestinationTraceIds"]
        )
    return out
