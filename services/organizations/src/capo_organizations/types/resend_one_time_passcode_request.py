"""Generated from Smithy shape ``com.amazonaws.organizations#ResendOneTimePasscodeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.one_time_passcode_resource_id


class ResendOneTimePasscodeRequest(TypedDict, closed=True):
    resource_id: "capo_organizations.types.one_time_passcode_resource_id.OneTimePasscodeResourceId"
    """<p>The ID of the resource that you want a new one-time passcode for, such as a handshake that requires one.</p> <p>The <a href="http://wikipedia.org/wiki/regex">regex pattern</a> for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResendOneTimePasscodeRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    return out
