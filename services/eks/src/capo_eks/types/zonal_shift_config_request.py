"""Generated from Smithy shape ``com.amazonaws.eks#ZonalShiftConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_boolean


class ZonalShiftConfigRequest(TypedDict, closed=True):
    enabled: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>If zonal shift is enabled, Amazon Web Services configures zonal autoshift for the cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ZonalShiftConfigRequest) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out
