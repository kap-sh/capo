"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListLensSharesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_share_summaries
    import capo_wellarchitected.types.next_token


class ListLensSharesOutput(TypedDict, closed=True):
    lens_share_summaries: NotRequired[
        "capo_wellarchitected.types.lens_share_summaries.LensShareSummaries"
    ]
    """<p>A list of lens share summaries.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLensSharesOutput:
    out: ListLensSharesOutput = {}  # type: ignore[typeddict-item]
    if data.get("LensShareSummaries") is not None:
        import capo_wellarchitected.types.lens_share_summaries

        out["lens_share_summaries"] = (
            capo_wellarchitected.types.lens_share_summaries._deserialize_json(
                data["LensShareSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
