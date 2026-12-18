"""Generated from Smithy shape ``com.amazonaws.workspacesweb#DisassociateSessionLoggerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class DisassociateSessionLoggerRequest(TypedDict, closed=True):
    portal_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the portal to disassociate from the a session logger.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateSessionLoggerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateSessionLoggerRequest:
    out: DisassociateSessionLoggerRequest = {}  # type: ignore[typeddict-item]
    if data.get("portalArn") is not None:
        out["portal_arn"] = data["portalArn"]
    else:
        out["portal_arn"] = ""
    return out
