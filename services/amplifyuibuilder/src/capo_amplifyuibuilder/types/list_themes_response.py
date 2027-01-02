"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ListThemesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.theme_summary_list


class ListThemesResponse(TypedDict, closed=True):
    entities: "capo_amplifyuibuilder.types.theme_summary_list.ThemeSummaryList"
    """<p>The list of themes for the Amplify app.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token that's returned if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThemesResponse:
    out: ListThemesResponse = {}  # type: ignore[typeddict-item]
    if data.get("entities") is not None:
        import capo_amplifyuibuilder.types.theme_summary_list

        out["entities"] = (
            capo_amplifyuibuilder.types.theme_summary_list._deserialize_json(
                data["entities"]
            )
        )
    else:
        out["entities"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
