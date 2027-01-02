"""Generated from Smithy shape ``com.amazonaws.outposts#ListOutpostsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.outpost_list_definition
    import capo_outposts.types.token


class ListOutpostsOutput(TypedDict, closed=True):
    outposts: NotRequired[
        "capo_outposts.types.outpost_list_definition.outpostListDefinition"
    ]
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOutpostsOutput:
    out: ListOutpostsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Outposts") is not None:
        import capo_outposts.types.outpost_list_definition

        out["outposts"] = capo_outposts.types.outpost_list_definition._deserialize_json(
            data["Outposts"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
