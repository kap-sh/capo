"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#ConnectionBasicAuthResponseParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.auth_header_parameters


class ConnectionBasicAuthResponseParameters(TypedDict, closed=True):
    username: NotRequired[
        "capo_cloudwatch_events.types.auth_header_parameters.AuthHeaderParameters"
    ]
    """<p>The user name to use for Basic authorization.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConnectionBasicAuthResponseParameters:
    out: ConnectionBasicAuthResponseParameters = {}  # type: ignore[typeddict-item]
    if data.get("Username") is not None:
        out["username"] = data["Username"]
    return out
