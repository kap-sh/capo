"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ConsolidatedPolicyV1``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError
from capo_cleanrooms.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cleanrooms.types.consolidated_policy_aggregation
    import capo_cleanrooms.types.consolidated_policy_custom
    import capo_cleanrooms.types.consolidated_policy_list


class ConsolidatedPolicyV1ListMember(TypedDict, closed=True):
    list: "capo_cleanrooms.types.consolidated_policy_list.ConsolidatedPolicyList"


class ConsolidatedPolicyV1AggregationMember(TypedDict, closed=True):
    aggregation: "capo_cleanrooms.types.consolidated_policy_aggregation.ConsolidatedPolicyAggregation"


class ConsolidatedPolicyV1CustomMember(TypedDict, closed=True):
    custom: "capo_cleanrooms.types.consolidated_policy_custom.ConsolidatedPolicyCustom"


ConsolidatedPolicyV1: TypeAlias = (
    ConsolidatedPolicyV1ListMember
    | ConsolidatedPolicyV1AggregationMember
    | ConsolidatedPolicyV1CustomMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConsolidatedPolicyV1:
    if data.get("list") is not None:
        import capo_cleanrooms.types.consolidated_policy_list

        return {
            "list": capo_cleanrooms.types.consolidated_policy_list._deserialize_json(
                data["list"]
            )
        }
    elif data.get("aggregation") is not None:
        import capo_cleanrooms.types.consolidated_policy_aggregation

        return {
            "aggregation": capo_cleanrooms.types.consolidated_policy_aggregation._deserialize_json(
                data["aggregation"]
            )
        }
    elif data.get("custom") is not None:
        import capo_cleanrooms.types.consolidated_policy_custom

        return {
            "custom": capo_cleanrooms.types.consolidated_policy_custom._deserialize_json(
                data["custom"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ConsolidatedPolicyV1: no recognized variant key")
