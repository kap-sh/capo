"""Generated from Smithy shape ``com.amazonaws.coda#ListCapabilityGrantsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.capability_grant_summary_list
    import capo_coda.types.next_token


class ListCapabilityGrantsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_coda.types.next_token.NextToken"]
    """<p>The pagination token to pass to the next request. This member is present only when more results are available.</p>"""
    capability_grants: (
        "capo_coda.types.capability_grant_summary_list.CapabilityGrantSummaryList"
    )
    """<p>A list of capability grants.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListCapabilityGrantsOutput:
    out: ListCapabilityGrantsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("CapabilityGrants") is not None:
        import capo_coda.types.capability_grant_summary_list

        out["capability_grants"] = (
            capo_coda.types.capability_grant_summary_list._deserialize_aws_json_1_0(
                data["CapabilityGrants"]
            )
        )
    else:
        out["capability_grants"] = []
    return out
