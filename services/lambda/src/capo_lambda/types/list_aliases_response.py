"""Generated from Smithy shape ``com.amazonaws.lambda#ListAliasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.alias_list
    import capo_lambda.types.string


class ListAliasesResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_lambda.types.string.String"]
    """<p>The pagination token that's included if more results are available.</p>"""
    aliases: NotRequired["capo_lambda.types.alias_list.AliasList"]
    """<p>A list of aliases.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAliasesResponse:
    out: ListAliasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("Aliases") is not None:
        import capo_lambda.types.alias_list

        out["aliases"] = capo_lambda.types.alias_list._deserialize_json(data["Aliases"])
    return out
