"""Generated from Smithy shape ``com.amazonaws.geoplaces#HighlightList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_places.types.highlight

HighlightList: TypeAlias = list["capo_geo_places.types.highlight.Highlight"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HighlightList:
    import capo_geo_places.types.highlight

    out: HighlightList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_places.types.highlight._deserialize_json(item))
    return out


def _redact_sensitive(value: HighlightList) -> list[Any]:
    import capo_geo_places.types.highlight

    return [capo_geo_places.types.highlight._redact_sensitive(item) for item in value]
