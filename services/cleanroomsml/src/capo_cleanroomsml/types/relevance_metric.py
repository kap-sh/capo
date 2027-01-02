"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#RelevanceMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cleanroomsml.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanroomsml.types.audience_size


class RelevanceMetric(TypedDict, closed=True):
    audience_size: "capo_cleanroomsml.types.audience_size.AudienceSize"
    score: NotRequired["float"]
    """<p>The relevance score of the generated audience.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RelevanceMetric:
    out: RelevanceMetric = {}  # type: ignore[typeddict-item]
    if data.get("audienceSize") is not None:
        import capo_cleanroomsml.types.audience_size

        out["audience_size"] = capo_cleanroomsml.types.audience_size._deserialize_json(
            data["audienceSize"]
        )
    else:
        raise DeserializationError("RelevanceMetric.audience_size required")
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    return out
