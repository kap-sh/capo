"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#CreateConnectionBasicAuthRequestParameters``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.auth_header_parameters
    import capo_cloudwatch_events.types.auth_header_parameters_sensitive


class CreateConnectionBasicAuthRequestParameters(TypedDict, closed=True):
    username: "capo_cloudwatch_events.types.auth_header_parameters.AuthHeaderParameters"
    """<p>The user name to use for Basic authorization.</p>"""
    password: "capo_cloudwatch_events.types.auth_header_parameters_sensitive.AuthHeaderParametersSensitive"
    """<p>The password associated with the user name to use for Basic authorization.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateConnectionBasicAuthRequestParameters) -> dict:
    out: dict = {}
    out["Username"] = value["username"]
    out["Password"] = value["password"]
    return out


def _redact_sensitive(
    value: CreateConnectionBasicAuthRequestParameters,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "password" in value:
        out["password"] = "*** Sensitive Data Redacted ***"
    return out
