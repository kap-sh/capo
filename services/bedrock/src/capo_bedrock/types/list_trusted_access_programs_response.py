"""Generated from Smithy shape ``com.amazonaws.bedrock#ListTrustedAccessProgramsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.trusted_access_program_summaries


class ListTrustedAccessProgramsResponse(TypedDict, closed=True):
    program_summaries: "capo_bedrock.types.trusted_access_program_summaries.TrustedAccessProgramSummaries"
    """<p>All visible programs with resolved participation, ordered by program ID. Always present, including an empty array when no programs are visible.</p>"""
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>Reserved for future pagination support. Currently omitted because the response contains the complete list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTrustedAccessProgramsResponse:
    out: ListTrustedAccessProgramsResponse = {}  # type: ignore[typeddict-item]
    if data.get("programSummaries") is not None:
        import capo_bedrock.types.trusted_access_program_summaries

        out["program_summaries"] = (
            capo_bedrock.types.trusted_access_program_summaries._deserialize_json(
                data["programSummaries"]
            )
        )
    else:
        out["program_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
