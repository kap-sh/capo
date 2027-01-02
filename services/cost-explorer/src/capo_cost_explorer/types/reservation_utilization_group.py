"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationUtilizationGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.attributes
    import capo_cost_explorer.types.reservation_aggregates
    import capo_cost_explorer.types.reservation_group_key
    import capo_cost_explorer.types.reservation_group_value


class ReservationUtilizationGroup(TypedDict, closed=True):
    key: NotRequired[
        "capo_cost_explorer.types.reservation_group_key.ReservationGroupKey"
    ]
    """<p>The key for a specific reservation attribute.</p>"""
    value: NotRequired[
        "capo_cost_explorer.types.reservation_group_value.ReservationGroupValue"
    ]
    """<p>The value of a specific reservation attribute.</p>"""
    attributes: NotRequired["capo_cost_explorer.types.attributes.Attributes"]
    """<p>The attributes for this group of reservations.</p>"""
    utilization: NotRequired[
        "capo_cost_explorer.types.reservation_aggregates.ReservationAggregates"
    ]
    """<p>How much you used this group of reservations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReservationUtilizationGroup:
    out: ReservationUtilizationGroup = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Attributes") is not None:
        import capo_cost_explorer.types.attributes

        out["attributes"] = (
            capo_cost_explorer.types.attributes._deserialize_aws_json_1_1(
                data["Attributes"]
            )
        )
    if data.get("Utilization") is not None:
        import capo_cost_explorer.types.reservation_aggregates

        out["utilization"] = (
            capo_cost_explorer.types.reservation_aggregates._deserialize_aws_json_1_1(
                data["Utilization"]
            )
        )
    return out
