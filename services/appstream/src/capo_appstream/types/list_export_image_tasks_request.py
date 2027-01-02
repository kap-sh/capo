"""Generated from Smithy shape ``com.amazonaws.appstream#ListExportImageTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.filters
    import capo_appstream.types.max_results
    import capo_appstream.types.string


class ListExportImageTasksRequest(TypedDict, closed=True):
    filters: NotRequired["capo_appstream.types.filters.Filters"]
    """<p>Optional filters to apply when listing export image tasks. Filters help you narrow down the results based on specific criteria.</p>"""
    max_results: NotRequired["capo_appstream.types.max_results.MaxResults"]
    """<p>The maximum number of export image tasks to return in a single request. The valid range is 1-500, with a default of 50.</p>"""
    next_token: NotRequired["capo_appstream.types.string.String"]
    """<p>The pagination token from a previous request. Use this to retrieve the next page of results when there are more tasks than the MaxResults limit.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListExportImageTasksRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_appstream.types.filters

        out["Filters"] = capo_appstream.types.filters._serialize_aws_json_1_1(
            value["filters"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListExportImageTasksRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_appstream.types.filters

        out["Filters"] = capo_appstream.types.filters._serialize_cbor(value["filters"])
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
