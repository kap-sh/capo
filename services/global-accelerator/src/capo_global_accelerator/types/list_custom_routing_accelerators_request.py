"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#ListCustomRoutingAcceleratorsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.generic_string
    import capo_global_accelerator.types.max_results


class ListCustomRoutingAcceleratorsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_global_accelerator.types.max_results.MaxResults"]
    """<p>The number of custom routing Global Accelerator objects that you want to return with this call. The default value is 10.</p>"""
    next_token: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The token for the next set of results. You receive this token from a previous call.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListCustomRoutingAcceleratorsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
