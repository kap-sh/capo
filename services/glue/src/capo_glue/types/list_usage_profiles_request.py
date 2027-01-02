"""Generated from Smithy shape ``com.amazonaws.glue#ListUsageProfilesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.orchestration_page_size200
    import capo_glue.types.orchestration_token


class ListUsageProfilesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_glue.types.orchestration_token.OrchestrationToken"]
    """<p>A continuation token, included if this is a continuation call.</p>"""
    max_results: NotRequired[
        "capo_glue.types.orchestration_page_size200.OrchestrationPageSize200"
    ]
    """<p>The maximum number of usage profiles to return in a single response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListUsageProfilesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
