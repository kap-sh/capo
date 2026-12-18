"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteRecommenderConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string


class DeleteRecommenderConfigurationRequest(TypedDict, closed=True):
    recommender_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the recommender model configuration. This identifier is displayed as the <b>Recommender ID</b> on the Amazon Pinpoint console.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteRecommenderConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteRecommenderConfigurationRequest:
    out: DeleteRecommenderConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("RecommenderId") is not None:
        out["recommender_id"] = data["RecommenderId"]
    else:
        out["recommender_id"] = ""
    return out
