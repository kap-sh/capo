"""Generated from Smithy shape ``com.amazonaws.iot#CreateCommandResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.command_arn
    import capo_iot.types.command_id


class CreateCommandResponse(TypedDict, closed=True):
    command_id: NotRequired["capo_iot.types.command_id.CommandId"]
    """<p>The unique identifier for the command.</p>"""
    command_arn: NotRequired["capo_iot.types.command_arn.CommandArn"]
    """<p>The Amazon Resource Number (ARN) of the command. For example, <code>arn:aws:iot:<region>:<accountid>:command/<commandId></code> </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCommandResponse:
    out: CreateCommandResponse = {}  # type: ignore[typeddict-item]
    if data.get("commandId") is not None:
        out["command_id"] = data["commandId"]
    if data.get("commandArn") is not None:
        out["command_arn"] = data["commandArn"]
    return out
