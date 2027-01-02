"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#GetCompositionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.composition


class GetCompositionResponse(TypedDict, closed=True):
    composition: NotRequired["capo_ivs_realtime.types.composition.Composition"]
    """<p>The Composition that was returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCompositionResponse:
    out: GetCompositionResponse = {}  # type: ignore[typeddict-item]
    if data.get("composition") is not None:
        import capo_ivs_realtime.types.composition

        out["composition"] = capo_ivs_realtime.types.composition._deserialize_json(
            data["composition"]
        )
    return out
