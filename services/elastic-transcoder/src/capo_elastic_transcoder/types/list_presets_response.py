"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#ListPresetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.id
    import capo_elastic_transcoder.types.presets


class ListPresetsResponse(TypedDict, closed=True):
    presets: NotRequired["capo_elastic_transcoder.types.presets.Presets"]
    """<p>An array of <code>Preset</code> objects.</p>"""
    next_page_token: NotRequired["capo_elastic_transcoder.types.id.Id"]
    """<p>A value that you use to access the second and subsequent pages of results, if any. When the presets fit on one page or when you've reached the last page of results, the value of <code>NextPageToken</code> is <code>null</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPresetsResponse:
    out: ListPresetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Presets") is not None:
        import capo_elastic_transcoder.types.presets

        out["presets"] = capo_elastic_transcoder.types.presets._deserialize_json(
            data["Presets"]
        )
    if data.get("NextPageToken") is not None:
        out["next_page_token"] = data["NextPageToken"]
    return out
