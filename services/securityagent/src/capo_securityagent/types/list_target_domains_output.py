"""Generated from Smithy shape ``com.amazonaws.securityagent#ListTargetDomainsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.next_token
    import capo_securityagent.types.target_domain_summary_list


class ListTargetDomainsOutput(TypedDict, closed=True):
    target_domain_summaries: NotRequired[
        "capo_securityagent.types.target_domain_summary_list.TargetDomainSummaryList"
    ]
    """<p>The list of target domain summaries.</p>"""
    next_token: NotRequired["capo_securityagent.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTargetDomainsOutput:
    out: ListTargetDomainsOutput = {}  # type: ignore[typeddict-item]
    if data.get("targetDomainSummaries") is not None:
        import capo_securityagent.types.target_domain_summary_list

        out["target_domain_summaries"] = (
            capo_securityagent.types.target_domain_summary_list._deserialize_json(
                data["targetDomainSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
