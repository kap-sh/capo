"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetOutcomesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.identifier
    import capo_frauddetector.types.outcomes_max_results
    import capo_frauddetector.types.string


class GetOutcomesRequest(TypedDict, closed=True):
    name: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>The name of the outcome or outcomes to get.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token for the request. </p>"""
    max_results: NotRequired[
        "capo_frauddetector.types.outcomes_max_results.OutcomesMaxResults"
    ]
    """<p>The maximum number of objects to return for the request. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetOutcomesRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
