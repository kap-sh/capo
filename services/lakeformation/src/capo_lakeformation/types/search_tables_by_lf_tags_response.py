"""Generated from Smithy shape ``com.amazonaws.lakeformation#SearchTablesByLFTagsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.table_lf_tags_list
    import capo_lakeformation.types.token


class SearchTablesByLFTagsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_lakeformation.types.token.Token"]
    """<p>A continuation token, present if the current list segment is not the last. On the first run, if you include a not null (a value) token you can get empty pages.</p>"""
    table_list: NotRequired[
        "capo_lakeformation.types.table_lf_tags_list.TableLFTagsList"
    ]
    """<p>A list of tables that meet the LF-tag conditions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchTablesByLFTagsResponse:
    out: SearchTablesByLFTagsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TableList") is not None:
        import capo_lakeformation.types.table_lf_tags_list

        out["table_list"] = (
            capo_lakeformation.types.table_lf_tags_list._deserialize_json(
                data["TableList"]
            )
        )
    return out
