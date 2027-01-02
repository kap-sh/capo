"""Generated from Smithy shape ``com.amazonaws.ec2#CancelSpotInstanceRequestsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.cancelled_spot_instance_request_list


class CancelSpotInstanceRequestsResult(TypedDict, closed=True):
    cancelled_spot_instance_requests: NotRequired[
        "capo_ec2.types.cancelled_spot_instance_request_list.CancelledSpotInstanceRequestList"
    ]
    """<p>The Spot Instance requests.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CancelSpotInstanceRequestsResult:
    out: CancelSpotInstanceRequestsResult = {}  # type: ignore[typeddict-item]
    child_cancelled_spot_instance_requests = el.find("spotInstanceRequestSet")
    if child_cancelled_spot_instance_requests is not None:
        import capo_ec2.types.cancelled_spot_instance_request_list

        out["cancelled_spot_instance_requests"] = (
            capo_ec2.types.cancelled_spot_instance_request_list._deserialize_ec2_query(
                child_cancelled_spot_instance_requests
            )
        )
    return out
