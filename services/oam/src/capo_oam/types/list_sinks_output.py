"""Generated from Smithy shape ``com.amazonaws.oam#ListSinksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_oam.types.list_sinks_items


class ListSinksOutput(TypedDict, closed=True):
    items: "capo_oam.types.list_sinks_items.ListSinksItems"
    """<p>An array of structures that contain the information about the returned sinks.</p>"""
    next_token: NotRequired["str"]
    """<p>The token to use when requesting the next set of sinks.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSinksOutput:
    out: ListSinksOutput = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_oam.types.list_sinks_items

        out["items"] = capo_oam.types.list_sinks_items._deserialize_json(data["Items"])
    else:
        out["items"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
