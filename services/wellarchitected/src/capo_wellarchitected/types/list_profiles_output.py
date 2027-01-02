"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListProfilesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.profile_summaries


class ListProfilesOutput(TypedDict, closed=True):
    profile_summaries: NotRequired[
        "capo_wellarchitected.types.profile_summaries.ProfileSummaries"
    ]
    """<p>Profile summaries.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfilesOutput:
    out: ListProfilesOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProfileSummaries") is not None:
        import capo_wellarchitected.types.profile_summaries

        out["profile_summaries"] = (
            capo_wellarchitected.types.profile_summaries._deserialize_json(
                data["ProfileSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
