"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListProfileSharesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.profile_share_summaries


class ListProfileSharesOutput(TypedDict, closed=True):
    profile_share_summaries: NotRequired[
        "capo_wellarchitected.types.profile_share_summaries.ProfileShareSummaries"
    ]
    """<p>Profile share summaries.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfileSharesOutput:
    out: ListProfileSharesOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProfileShareSummaries") is not None:
        import capo_wellarchitected.types.profile_share_summaries

        out["profile_share_summaries"] = (
            capo_wellarchitected.types.profile_share_summaries._deserialize_json(
                data["ProfileShareSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
