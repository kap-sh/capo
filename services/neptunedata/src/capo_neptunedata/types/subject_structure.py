"""Generated from Smithy shape ``com.amazonaws.neptunedata#SubjectStructure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.predicates


class SubjectStructure(TypedDict, closed=True):
    count: NotRequired["int"]
    """<p>Number of occurrences of this specific structure.</p>"""
    predicates: NotRequired["capo_neptunedata.types.predicates.Predicates"]
    """<p>A list of predicates present in this specific structure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubjectStructure:
    out: SubjectStructure = {}  # type: ignore[typeddict-item]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("predicates") is not None:
        import capo_neptunedata.types.predicates

        out["predicates"] = capo_neptunedata.types.predicates._deserialize_json(
            data["predicates"]
        )
    return out
