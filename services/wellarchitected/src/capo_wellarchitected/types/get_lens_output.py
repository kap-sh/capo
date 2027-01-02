"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetLensOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens


class GetLensOutput(TypedDict, closed=True):
    lens: NotRequired["capo_wellarchitected.types.lens.Lens"]
    """<p>A lens return object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLensOutput:
    out: GetLensOutput = {}  # type: ignore[typeddict-item]
    if data.get("Lens") is not None:
        import capo_wellarchitected.types.lens

        out["lens"] = capo_wellarchitected.types.lens._deserialize_json(data["Lens"])
    return out
