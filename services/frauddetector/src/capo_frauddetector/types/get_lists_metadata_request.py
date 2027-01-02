"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetListsMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.lists_metadata_max_results
    import capo_frauddetector.types.next_token
    import capo_frauddetector.types.no_dash_identifier


class GetListsMetadataRequest(TypedDict, closed=True):
    name: NotRequired["capo_frauddetector.types.no_dash_identifier.noDashIdentifier"]
    """<p> The name of the list. </p>"""
    next_token: NotRequired["capo_frauddetector.types.next_token.nextToken"]
    """<p> The next token for the subsequent request. </p>"""
    max_results: NotRequired[
        "capo_frauddetector.types.lists_metadata_max_results.ListsMetadataMaxResults"
    ]
    """<p> The maximum number of objects to return for the request. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetListsMetadataRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
