"""Generated from Smithy shape ``com.amazonaws.xray#InsightImpactGraphEdge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.nullable_integer


class InsightImpactGraphEdge(TypedDict, closed=True):
    reference_id: NotRequired["capo_xray.types.nullable_integer.NullableInteger"]
    """<p>Identifier of the edge. Unique within a service map.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightImpactGraphEdge:
    out: InsightImpactGraphEdge = {}  # type: ignore[typeddict-item]
    if data.get("ReferenceId") is not None:
        out["reference_id"] = data["ReferenceId"]
    return out
