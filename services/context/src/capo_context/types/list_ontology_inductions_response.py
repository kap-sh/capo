"""Generated from Smithy shape ``com.amazonaws.context#ListOntologyInductionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.ontology_induction_summaries
    import capo_context.types.pagination_token


class ListOntologyInductionsResponse(TypedDict, closed=True):
    items: "capo_context.types.ontology_induction_summaries.OntologyInductionSummaries"
    """<p>The ontology inductions in your account. Always present, and empty when there are none.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>The token for the next page of results. Absent on the last page.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListOntologyInductionsResponse:
    out: ListOntologyInductionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_context.types.ontology_induction_summaries

        out["items"] = (
            capo_context.types.ontology_induction_summaries._deserialize_cbor(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
