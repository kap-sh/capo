"""Generated from Smithy shape ``com.amazonaws.connect#RelationshipCardinalityReduction``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError, SerializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.aggregate_reduction
    import capo_connect.types.single_event_selection


class RelationshipCardinalityReductionSingleEventSelectionMember(
    TypedDict, closed=True
):
    SingleEventSelection: (
        "capo_connect.types.single_event_selection.SingleEventSelection"
    )


class RelationshipCardinalityReductionAggregateReductionMember(TypedDict, closed=True):
    AggregateReduction: "capo_connect.types.aggregate_reduction.AggregateReduction"


RelationshipCardinalityReduction: TypeAlias = (
    RelationshipCardinalityReductionSingleEventSelectionMember
    | RelationshipCardinalityReductionAggregateReductionMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RelationshipCardinalityReduction) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RelationshipCardinalityReduction: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SingleEventSelection" in value:
        import capo_connect.types.single_event_selection

        return {
            "SingleEventSelection": capo_connect.types.single_event_selection._serialize_json(
                value["SingleEventSelection"]
            )
        }
    elif "AggregateReduction" in value:
        import capo_connect.types.aggregate_reduction

        return {
            "AggregateReduction": capo_connect.types.aggregate_reduction._serialize_json(
                value["AggregateReduction"]
            )
        }
    else:
        raise SerializationError("RelationshipCardinalityReduction: no variant present")


def _deserialize_json(data: dict) -> RelationshipCardinalityReduction:
    if data.get("SingleEventSelection") is not None:
        import capo_connect.types.single_event_selection

        return {
            "SingleEventSelection": capo_connect.types.single_event_selection._deserialize_json(
                data["SingleEventSelection"]
            )
        }
    elif data.get("AggregateReduction") is not None:
        import capo_connect.types.aggregate_reduction

        return {
            "AggregateReduction": capo_connect.types.aggregate_reduction._deserialize_json(
                data["AggregateReduction"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "RelationshipCardinalityReduction: no recognized variant key"
        )
