"""Generated from Smithy shape ``com.amazonaws.health#DescribeEntityAggregatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.entity_aggregate_list


class DescribeEntityAggregatesResponse(TypedDict, closed=True):
    entity_aggregates: NotRequired[
        "capo_health.types.entity_aggregate_list.EntityAggregateList"
    ]
    """<p>The number of entities that are affected by each of the specified events.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEntityAggregatesResponse:
    out: DescribeEntityAggregatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("entityAggregates") is not None:
        import capo_health.types.entity_aggregate_list

        out["entity_aggregates"] = (
            capo_health.types.entity_aggregate_list._deserialize_aws_json_1_1(
                data["entityAggregates"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeEntityAggregatesResponse:
    out: DescribeEntityAggregatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("entityAggregates") is not None:
        import capo_health.types.entity_aggregate_list

        out["entity_aggregates"] = (
            capo_health.types.entity_aggregate_list._deserialize_cbor(
                data["entityAggregates"]
            )
        )
    return out
