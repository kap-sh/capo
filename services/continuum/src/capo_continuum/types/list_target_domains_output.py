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
def serialize_json(value: ListTargetDomainsOutput) -> dict:
    out: dict = {}
    if "target_domain_summaries" in value:
        import capo_continuum.types.target_domain_summary_list

        out["targetDomainSummaries"] = (
            capo_continuum.types.target_domain_summary_list.serialize_json(
                value["target_domain_summaries"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListTargetDomainsOutput:
    out: ListTargetDomainsOutput = {}  # type: ignore[typeddict-item]
    if data.get("targetDomainSummaries") is not None:
        import capo_continuum.types.target_domain_summary_list

        out["target_domain_summaries"] = (
            capo_continuum.types.target_domain_summary_list.deserialize_json(
                data["targetDomainSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
