"""Generated from Smithy shape ``com.amazonaws.assurance#AcceptInvitationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn


class AcceptInvitationInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment that sent the invitation. At most one active or pending invitation exists for a given account and environment at a time.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AcceptInvitationInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    return out


def deserialize_cbor(data: dict) -> AcceptInvitationInput:
    out: AcceptInvitationInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    return out
