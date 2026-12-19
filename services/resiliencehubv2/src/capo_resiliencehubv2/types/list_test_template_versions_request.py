"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListTestTemplateVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.max_results
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.service_owned_arn


class ListTestTemplateVersionsRequest(TypedDict, closed=True):
    test_template_arn: "capo_resiliencehubv2.types.service_owned_arn.ServiceOwnedArn"
    """<p>The ARN of the test template to list versions for.</p>"""
    max_results: NotRequired["capo_resiliencehubv2.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single call. The default is 100.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTestTemplateVersionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTestTemplateVersionsRequest:
    out: ListTestTemplateVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("testTemplateArn") is not None:
        out["test_template_arn"] = data["testTemplateArn"]
    else:
        out["test_template_arn"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
