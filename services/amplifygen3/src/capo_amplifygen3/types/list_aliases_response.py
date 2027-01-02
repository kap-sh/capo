"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListAliasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.alias_summary_list
    import capo_amplifygen3.types.next_token


class ListAliasesResponse(TypedDict, closed=True):
    aliases: "capo_amplifygen3.types.alias_summary_list.AliasSummaryList"
    """<p>The aliases.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAliasesResponse:
    out: ListAliasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Aliases") is not None:
        import capo_amplifygen3.types.alias_summary_list

        out["aliases"] = capo_amplifygen3.types.alias_summary_list._deserialize_json(
            data["Aliases"]
        )
    else:
        out["aliases"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
