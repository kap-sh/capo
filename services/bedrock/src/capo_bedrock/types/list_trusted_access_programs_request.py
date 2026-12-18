"""Generated from Smithy shape ``com.amazonaws.bedrock#ListTrustedAccessProgramsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.max_results
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.project_identifier


class ListTrustedAccessProgramsRequest(TypedDict, closed=True):
    project_identifier: NotRequired[
        "capo_bedrock.types.project_identifier.ProjectIdentifier"
    ]
    """<p>The ID or ARN of a named Bedrock project owned by the calling account in this Region. When omitted, resolves participation for the calling account, including participation inherited from its current organization. When specified, resolves participation for the project, including participation inherited from the account and its current organization. You cannot specify the default project. Omit this field to resolve its inherited participation. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>"""
    max_results: NotRequired["capo_bedrock.types.max_results.MaxResults"]
    """<p>Reserved for future pagination support. Currently ignored; the response includes all visible programs.</p>"""
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>Reserved for future pagination support. Omit this field.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTrustedAccessProgramsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTrustedAccessProgramsRequest:
    out: ListTrustedAccessProgramsRequest = {}  # type: ignore[typeddict-item]
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
