"""Generated from Smithy shape ``com.amazonaws.kendra#ListEntityPersonasRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.experience_id
    import capo_kendra.types.index_id
    import capo_kendra.types.max_results_integer_for_list_entity_personas_request
    import capo_kendra.types.next_token


class ListEntityPersonasRequest(TypedDict, closed=True):
    id: "capo_kendra.types.experience_id.ExperienceId"
    """<p>The identifier of your Amazon Kendra experience.</p>"""
    index_id: "capo_kendra.types.index_id.IndexId"
    """<p>The identifier of the index for your Amazon Kendra experience.</p>"""
    next_token: NotRequired["capo_kendra.types.next_token.NextToken"]
    """<p>If the previous response was incomplete (because there is more data to retrieve), Amazon Kendra returns a pagination token in the response. You can use this pagination token to retrieve the next set of users or groups.</p>"""
    max_results: NotRequired[
        "capo_kendra.types.max_results_integer_for_list_entity_personas_request.MaxResultsIntegerForListEntityPersonasRequest"
    ]
    """<p>The maximum number of returned users or groups.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListEntityPersonasRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["IndexId"] = value["index_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
