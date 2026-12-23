"""Generated from Smithy shape ``com.amazonaws.account#PutMpaConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.mpa_session_arn


class PutMpaConfigurationResponse(TypedDict, closed=True):
    current_team_session_arn: NotRequired[
        "capo_account.types.mpa_session_arn.MpaSessionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the approval session for the currently associated team. This member is present only when you change an existing team.</p>"""
    new_team_session_arn: NotRequired[
        "capo_account.types.mpa_session_arn.MpaSessionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the approval session for the new team.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutMpaConfigurationResponse) -> dict:
    out: dict = {}
    if "current_team_session_arn" in value:
        out["CurrentTeamSessionArn"] = value["current_team_session_arn"]
    if "new_team_session_arn" in value:
        out["NewTeamSessionArn"] = value["new_team_session_arn"]
    return out


def deserialize_json(data: dict) -> PutMpaConfigurationResponse:
    out: PutMpaConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("CurrentTeamSessionArn") is not None:
        out["current_team_session_arn"] = data["CurrentTeamSessionArn"]
    if data.get("NewTeamSessionArn") is not None:
        out["new_team_session_arn"] = data["NewTeamSessionArn"]
    return out
