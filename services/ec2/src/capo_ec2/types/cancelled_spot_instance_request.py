"""Generated from Smithy shape ``com.amazonaws.ec2#CancelledSpotInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.cancel_spot_instance_request_state
    import capo_ec2.types.string


class CancelledSpotInstanceRequest(TypedDict, closed=True):
    spot_instance_request_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Spot Instance request.</p>"""
    state: NotRequired[
        "capo_ec2.types.cancel_spot_instance_request_state.CancelSpotInstanceRequestState"
    ]
    """<p>The state of the Spot Instance request.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CancelledSpotInstanceRequest:
    out: CancelledSpotInstanceRequest = {}  # type: ignore[typeddict-item]
    child_spot_instance_request_id = el.find("spotInstanceRequestId")
    if child_spot_instance_request_id is not None:
        out["spot_instance_request_id"] = str(child_spot_instance_request_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.cancel_spot_instance_request_state

        out["state"] = (
            capo_ec2.types.cancel_spot_instance_request_state._deserialize_ec2_query(
                child_state
            )
        )
    return out
