"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ExportComponentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component_list


class ExportComponentsResponse(TypedDict, closed=True):
    entities: "capo_amplifyuibuilder.types.component_list.ComponentList"
    """<p>Represents the configuration of the exported components.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportComponentsResponse:
    out: ExportComponentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("entities") is not None:
        import capo_amplifyuibuilder.types.component_list

        out["entities"] = capo_amplifyuibuilder.types.component_list._deserialize_json(
            data["entities"]
        )
    else:
        out["entities"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
