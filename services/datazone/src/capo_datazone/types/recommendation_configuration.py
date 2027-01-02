"""Generated from Smithy shape ``com.amazonaws.datazone#RecommendationConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class RecommendationConfiguration(TypedDict, closed=True):
    enable_business_name_generation: NotRequired["bool"]
    """<p>Specifies whether automatic business name generation is to be enabled or not as part of the recommendation configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationConfiguration) -> dict:
    out: dict = {}
    if "enable_business_name_generation" in value:
        out["enableBusinessNameGeneration"] = value["enable_business_name_generation"]
    return out


def _deserialize_json(data: dict) -> RecommendationConfiguration:
    out: RecommendationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("enableBusinessNameGeneration") is not None:
        out["enable_business_name_generation"] = data["enableBusinessNameGeneration"]
    return out
