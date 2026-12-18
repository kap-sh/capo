"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListAssertionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.assertion_source
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token


class ListAssertionsRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    source: NotRequired["capo_resiliencehubv2.types.assertion_source.AssertionSource"]
    """<p>Filter assertions by source type.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def serialize_json(value: ListAssertionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAssertionsRequest:
    out: ListAssertionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("source") is not None:
        import capo_resiliencehubv2.types.assertion_source

        out["source"] = capo_resiliencehubv2.types.assertion_source.deserialize_json(
            data["source"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
