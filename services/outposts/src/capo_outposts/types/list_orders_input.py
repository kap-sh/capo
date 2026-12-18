"""Generated from Smithy shape ``com.amazonaws.outposts#ListOrdersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.max_results1000
    import capo_outposts.types.outpost_identifier
    import capo_outposts.types.token


class ListOrdersInput(TypedDict, closed=True):
    outpost_identifier_filter: NotRequired[
        "capo_outposts.types.outpost_identifier.OutpostIdentifier"
    ]
    """<p> The ID or the Amazon Resource Name (ARN) of the Outpost. </p>"""
    next_token: NotRequired["capo_outposts.types.token.Token"]
    max_results: NotRequired["capo_outposts.types.max_results1000.MaxResults1000"]


# --- restJson1 ser/de ---
def serialize_json(value: ListOrdersInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListOrdersInput:
    out: ListOrdersInput = {}  # type: ignore[typeddict-item]
    if data.get("OutpostIdentifierFilter") is not None:
        out["outpost_identifier_filter"] = data["OutpostIdentifierFilter"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
