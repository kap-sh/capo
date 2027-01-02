"""Generated from Smithy shape ``com.amazonaws.ec2#CancelSpotFleetRequestsSuccessItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.batch_state
    import capo_ec2.types.string


class CancelSpotFleetRequestsSuccessItem(TypedDict, closed=True):
    current_spot_fleet_request_state: NotRequired[
        "capo_ec2.types.batch_state.BatchState"
    ]
    """<p>The current state of the Spot Fleet request.</p>"""
    previous_spot_fleet_request_state: NotRequired[
        "capo_ec2.types.batch_state.BatchState"
    ]
    """<p>The previous state of the Spot Fleet request.</p>"""
    spot_fleet_request_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Spot Fleet request.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CancelSpotFleetRequestsSuccessItem:
    out: CancelSpotFleetRequestsSuccessItem = {}  # type: ignore[typeddict-item]
    child_current_spot_fleet_request_state = el.find("currentSpotFleetRequestState")
    if child_current_spot_fleet_request_state is not None:
        import capo_ec2.types.batch_state

        out["current_spot_fleet_request_state"] = (
            capo_ec2.types.batch_state._deserialize_ec2_query(
                child_current_spot_fleet_request_state
            )
        )
    child_previous_spot_fleet_request_state = el.find("previousSpotFleetRequestState")
    if child_previous_spot_fleet_request_state is not None:
        import capo_ec2.types.batch_state

        out["previous_spot_fleet_request_state"] = (
            capo_ec2.types.batch_state._deserialize_ec2_query(
                child_previous_spot_fleet_request_state
            )
        )
    child_spot_fleet_request_id = el.find("spotFleetRequestId")
    if child_spot_fleet_request_id is not None:
        out["spot_fleet_request_id"] = str(child_spot_fleet_request_id.text or "")
    return out
