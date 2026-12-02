"""Generated from Smithy shape ``com.amazonaws.context#ListOntologiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.max_results
    import capo_context.types.pagination_token


class ListOntologiesRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_context.types.max_results.MaxResults"]
    """<p>The maximum number of ontology summaries to return in one page, 1–100. Defaults to 50. A value outside this range fails with ValidationException. AWS Context doesn't clamp it.</p>"""
    next_token: NotRequired["capo_context.types.pagination_token.PaginationToken"]
    """<p>Opaque continuation token from a prior response's nextToken. Omit on the first page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListOntologiesRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListOntologiesRequest:
    out: ListOntologiesRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
