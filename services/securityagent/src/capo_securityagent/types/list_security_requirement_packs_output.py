"""Generated from Smithy shape ``com.amazonaws.securityagent#ListSecurityRequirementPacksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.next_token
    import capo_securityagent.types.security_requirement_pack_summary_list


class ListSecurityRequirementPacksOutput(TypedDict, closed=True):
    security_requirement_pack_summaries: "capo_securityagent.types.security_requirement_pack_summary_list.SecurityRequirementPackSummaryList"
    """<p>The list of security requirement pack summaries.</p>"""
    next_token: NotRequired["capo_securityagent.types.next_token.NextToken"]
    """<p>The pagination token to use in a subsequent request to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSecurityRequirementPacksOutput:
    out: ListSecurityRequirementPacksOutput = {}  # type: ignore[typeddict-item]
    if data.get("securityRequirementPackSummaries") is not None:
        import capo_securityagent.types.security_requirement_pack_summary_list

        out["security_requirement_pack_summaries"] = (
            capo_securityagent.types.security_requirement_pack_summary_list._deserialize_json(
                data["securityRequirementPackSummaries"]
            )
        )
    else:
        out["security_requirement_pack_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
