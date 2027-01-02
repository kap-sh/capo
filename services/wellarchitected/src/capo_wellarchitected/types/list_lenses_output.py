"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListLensesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_summaries
    import capo_wellarchitected.types.next_token


class ListLensesOutput(TypedDict, closed=True):
    lens_summaries: NotRequired[
        "capo_wellarchitected.types.lens_summaries.LensSummaries"
    ]
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLensesOutput:
    out: ListLensesOutput = {}  # type: ignore[typeddict-item]
    if data.get("LensSummaries") is not None:
        import capo_wellarchitected.types.lens_summaries

        out["lens_summaries"] = (
            capo_wellarchitected.types.lens_summaries._deserialize_json(
                data["LensSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
