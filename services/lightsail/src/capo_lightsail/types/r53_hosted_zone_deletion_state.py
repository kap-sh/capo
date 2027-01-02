"""Generated from Smithy shape ``com.amazonaws.lightsail#R53HostedZoneDeletionState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.r53_hosted_zone_deletion_state_code
    import capo_lightsail.types.string


class R53HostedZoneDeletionState(TypedDict, closed=True):
    code: NotRequired[
        "capo_lightsail.types.r53_hosted_zone_deletion_state_code.R53HostedZoneDeletionStateCode"
    ]
    """<p>The status code for the deletion state.</p> <p>Following are the possible values:</p> <ul> <li> <p> <code>SUCCEEDED</code> - The hosted zone was successfully deleted.</p> </li> <li> <p> <code>PENDING</code> - The hosted zone deletion is in progress.</p> </li> <li> <p> <code>FAILED</code> - The hosted zone deletion failed.</p> </li> <li> <p> <code>STARTED</code> - The hosted zone deletion started.</p> </li> </ul>"""
    message: NotRequired["capo_lightsail.types.string.string"]
    """<p>The message that describes the reason for the status code.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> R53HostedZoneDeletionState:
    out: R53HostedZoneDeletionState = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_lightsail.types.r53_hosted_zone_deletion_state_code

        out["code"] = (
            capo_lightsail.types.r53_hosted_zone_deletion_state_code._deserialize_aws_json_1_1(
                data["code"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
