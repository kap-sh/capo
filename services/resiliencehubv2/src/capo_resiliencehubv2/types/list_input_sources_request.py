"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListInputSourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.input_source_type
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token


class ListInputSourcesRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    type: NotRequired["capo_resiliencehubv2.types.input_source_type.InputSourceType"]
    """<p>Filter input sources by type.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def serialize_json(value: ListInputSourcesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListInputSourcesRequest:
    out: ListInputSourcesRequest = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("type") is not None:
        import capo_resiliencehubv2.types.input_source_type

        out["type"] = capo_resiliencehubv2.types.input_source_type.deserialize_json(
            data["type"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
