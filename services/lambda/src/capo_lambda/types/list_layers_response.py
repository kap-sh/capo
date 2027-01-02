"""Generated from Smithy shape ``com.amazonaws.lambda#ListLayersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.layers_list
    import capo_lambda.types.string


class ListLayersResponse(TypedDict, closed=True):
    next_marker: NotRequired["capo_lambda.types.string.String"]
    """<p>A pagination token returned when the response doesn't contain all layers.</p>"""
    layers: NotRequired["capo_lambda.types.layers_list.LayersList"]
    """<p>A list of function layers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLayersResponse:
    out: ListLayersResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("Layers") is not None:
        import capo_lambda.types.layers_list

        out["layers"] = capo_lambda.types.layers_list._deserialize_json(data["Layers"])
    return out
