"""Generated from Smithy shape ``com.amazonaws.continuum#ListTargetDomainsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.next_token
    import capo_continuum.types.target_domain_summary_list


class ListTargetDomainsOutput(TypedDict, closed=True):
    target_domain_summaries: NotRequired[
        "capo_continuum.types.target_domain_summary_list.TargetDomainSummaryList"
    ]
    """<p>List of target domain summaries.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>Token for next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTargetDomainsOutput:
    out: ListTargetDomainsOutput = {}  # type: ignore[typeddict-item]
    if data.get("targetDomainSummaries") is not None:
        import capo_continuum.types.target_domain_summary_list

        out["target_domain_summaries"] = (
            capo_continuum.types.target_domain_summary_list._deserialize_json(
                data["targetDomainSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
