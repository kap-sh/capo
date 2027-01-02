"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListVPCEConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.integer
    import capo_device_farm.types.pagination_token


class ListVPCEConfigurationsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>An integer that specifies the maximum number of items you want to return in the API response.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListVPCEConfigurationsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
