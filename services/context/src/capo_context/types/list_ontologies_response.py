"""Generated from Smithy shape ``com.amazonaws.context#ListOntologiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_summaries
    import capo_context.types.pagination_token


class ListOntologiesResponse(TypedDict, closed=True):
    items: "capo_context.types.ontology_summaries.OntologySummaries"
    """<p>One entry for each ontology that you own. Always present, and empty when you have none.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>The token for the next page of results. Pass it as <code>nextToken</code> in your next request. Absent on the last page. Treat the token as opaque.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListOntologiesResponse) -> dict:
    out: dict = {}
    import capo_context.types.ontology_summaries

    out["items"] = capo_context.types.ontology_summaries.serialize_cbor(value["items"])
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListOntologiesResponse:
    out: ListOntologiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_context.types.ontology_summaries

        out["items"] = capo_context.types.ontology_summaries.deserialize_cbor(
            data["items"]
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
