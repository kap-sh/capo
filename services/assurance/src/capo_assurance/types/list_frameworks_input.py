"""Generated from Smithy shape ``com.amazonaws.assurance#ListFrameworksInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_type
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token


class ListFrameworksInput(TypedDict, closed=True):
    type: NotRequired["capo_assurance.types.framework_type.FrameworkType"]
    """<p>The optional filter. Values are MANAGED, CUSTOM, or omit for both.</p>"""
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListFrameworksInput) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_assurance.types.framework_type

        out["type"] = capo_assurance.types.framework_type.serialize_cbor(value["type"])
    out["environmentArn"] = value["environment_arn"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListFrameworksInput:
    out: ListFrameworksInput = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_assurance.types.framework_type

        out["type"] = capo_assurance.types.framework_type.deserialize_cbor(data["type"])
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
