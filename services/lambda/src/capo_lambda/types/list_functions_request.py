"""Generated from Smithy shape ``com.amazonaws.lambda#ListFunctionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.function_version
    import capo_lambda.types.master_region
    import capo_lambda.types.max_list_items
    import capo_lambda.types.string


class ListFunctionsRequest(TypedDict, closed=True):
    master_region: NotRequired["capo_lambda.types.master_region.MasterRegion"]
    """<p>For Lambda@Edge functions, the Amazon Web Services Region of the master function. For example, <code>us-east-1</code> filters the list of functions to include only Lambda@Edge functions replicated from a master function in US East (N. Virginia). If specified, you must set <code>FunctionVersion</code> to <code>ALL</code>.</p>"""
    function_version: NotRequired["capo_lambda.types.function_version.FunctionVersion"]
    """<p>Set to <code>ALL</code> to include entries for all published versions of each function.</p>"""
    marker: NotRequired["capo_lambda.types.string.String"]
    """<p>Specify the pagination token that's returned by a previous request to retrieve the next page of results.</p>"""
    max_items: NotRequired["capo_lambda.types.max_list_items.MaxListItems"]
    """<p>The maximum number of functions to return in the response. Note that <code>ListFunctions</code> returns a maximum of 50 items in each response, even if you set the number higher.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListFunctionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListFunctionsRequest:
    out: ListFunctionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MasterRegion") is not None:
        out["master_region"] = data["MasterRegion"]
    if data.get("FunctionVersion") is not None:
        import capo_lambda.types.function_version

        out["function_version"] = capo_lambda.types.function_version.deserialize_json(
            data["FunctionVersion"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("MaxItems") is not None:
        out["max_items"] = data["MaxItems"]
    return out
