"""Generated from Smithy shape ``com.amazonaws.qconnect#RecommendationTriggerData``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.query_recommendation_trigger_data


class RecommendationTriggerDataQueryMember(TypedDict, closed=True):
    query: "capo_qconnect.types.query_recommendation_trigger_data.QueryRecommendationTriggerData"


RecommendationTriggerData: TypeAlias = (
    RecommendationTriggerDataQueryMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationTriggerData:
    if data.get("query") is not None:
        import capo_qconnect.types.query_recommendation_trigger_data

        return {
            "query": capo_qconnect.types.query_recommendation_trigger_data._deserialize_json(
                data["query"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "RecommendationTriggerData: no recognized variant key"
        )


def _redact_sensitive(value: RecommendationTriggerData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "query" in value:
        import capo_qconnect.types.query_recommendation_trigger_data

        out["query"] = (
            capo_qconnect.types.query_recommendation_trigger_data._redact_sensitive(
                value["query"]
            )
        )
    return out
