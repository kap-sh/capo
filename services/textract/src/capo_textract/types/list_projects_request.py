"""Generated from Smithy shape ``com.amazonaws.textract#ListProjectsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.blueprint_filter
    import capo_textract.types.intelligence_pagination_token
    import capo_textract.types.max_results


class ListProjectsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_textract.types.max_results.MaxResults"]
    """<p>The maximum number of projects to return in each page of results. If you don't specify a value, the service selects a default page size. Use the <code>NextToken</code> value in the response to retrieve any remaining results.</p>"""
    next_token: NotRequired[
        "capo_textract.types.intelligence_pagination_token.IntelligencePaginationToken"
    ]
    """<p>A pagination token returned from a previous call to <code>ListProjects</code>. Use it to retrieve the next page of results.</p>"""
    blueprint_filter: NotRequired[
        "capo_textract.types.blueprint_filter.BlueprintFilter"
    ]
    """<p>A filter that limits the results to projects associated with the specified blueprint.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListProjectsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "blueprint_filter" in value:
        import capo_textract.types.blueprint_filter

        out["BlueprintFilter"] = (
            capo_textract.types.blueprint_filter.serialize_aws_json_1_1(
                value["blueprint_filter"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListProjectsRequest:
    out: ListProjectsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("BlueprintFilter") is not None:
        import capo_textract.types.blueprint_filter

        out["blueprint_filter"] = (
            capo_textract.types.blueprint_filter.deserialize_aws_json_1_1(
                data["BlueprintFilter"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListProjectsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "blueprint_filter" in value:
        import capo_textract.types.blueprint_filter

        out["BlueprintFilter"] = capo_textract.types.blueprint_filter.serialize_cbor(
            value["blueprint_filter"]
        )
    return out


def deserialize_cbor(data: dict) -> ListProjectsRequest:
    out: ListProjectsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("BlueprintFilter") is not None:
        import capo_textract.types.blueprint_filter

        out["blueprint_filter"] = capo_textract.types.blueprint_filter.deserialize_cbor(
            data["BlueprintFilter"]
        )
    return out
