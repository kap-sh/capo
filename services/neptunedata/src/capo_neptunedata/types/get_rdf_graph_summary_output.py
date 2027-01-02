"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetRDFGraphSummaryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.rdf_graph_summary_value_map


class GetRDFGraphSummaryOutput(TypedDict, closed=True):
    status_code: NotRequired["int"]
    """<p>The HTTP return code of the request. If the request succeeded, the code is 200.</p>"""
    payload: NotRequired[
        "capo_neptunedata.types.rdf_graph_summary_value_map.RDFGraphSummaryValueMap"
    ]
    """<p>Payload for an RDF graph summary response</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRDFGraphSummaryOutput:
    out: GetRDFGraphSummaryOutput = {}  # type: ignore[typeddict-item]
    if data.get("payload") is not None:
        import capo_neptunedata.types.rdf_graph_summary_value_map

        out["payload"] = (
            capo_neptunedata.types.rdf_graph_summary_value_map._deserialize_json(
                data["payload"]
            )
        )
    return out
