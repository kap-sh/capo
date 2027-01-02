"""Generated from Smithy shape ``com.amazonaws.eks#ZonalShiftConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_boolean


class ZonalShiftConfigResponse(TypedDict, closed=True):
    enabled: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>Whether the zonal shift is enabled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ZonalShiftConfigResponse:
    out: ZonalShiftConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out
