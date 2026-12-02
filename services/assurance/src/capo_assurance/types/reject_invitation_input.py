"""Generated from Smithy shape ``com.amazonaws.assurance#RejectInvitationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn


class RejectInvitationInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment that sent the invitation.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RejectInvitationInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    return out


def deserialize_cbor(data: dict) -> RejectInvitationInput:
    out: RejectInvitationInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    return out
