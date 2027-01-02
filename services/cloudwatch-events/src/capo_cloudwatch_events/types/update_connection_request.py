"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#UpdateConnectionRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection_authorization_type
    import capo_cloudwatch_events.types.connection_description
    import capo_cloudwatch_events.types.connection_name
    import capo_cloudwatch_events.types.update_connection_auth_request_parameters


class UpdateConnectionRequest(TypedDict, closed=True):
    name: "capo_cloudwatch_events.types.connection_name.ConnectionName"
    """<p>The name of the connection to update.</p>"""
    description: NotRequired[
        "capo_cloudwatch_events.types.connection_description.ConnectionDescription"
    ]
    """<p>A description for the connection.</p>"""
    authorization_type: NotRequired[
        "capo_cloudwatch_events.types.connection_authorization_type.ConnectionAuthorizationType"
    ]
    """<p>The type of authorization to use for the connection.</p>"""
    auth_parameters: NotRequired[
        "capo_cloudwatch_events.types.update_connection_auth_request_parameters.UpdateConnectionAuthRequestParameters"
    ]
    """<p>The authorization parameters to use for the connection.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateConnectionRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "authorization_type" in value:
        import capo_cloudwatch_events.types.connection_authorization_type

        out["AuthorizationType"] = (
            capo_cloudwatch_events.types.connection_authorization_type._serialize_aws_json_1_1(
                value["authorization_type"]
            )
        )
    if "auth_parameters" in value:
        import capo_cloudwatch_events.types.update_connection_auth_request_parameters

        out["AuthParameters"] = (
            capo_cloudwatch_events.types.update_connection_auth_request_parameters._serialize_aws_json_1_1(
                value["auth_parameters"]
            )
        )
    return out


def _redact_sensitive(value: UpdateConnectionRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "auth_parameters" in value:
        import capo_cloudwatch_events.types.update_connection_auth_request_parameters

        out["auth_parameters"] = (
            capo_cloudwatch_events.types.update_connection_auth_request_parameters._redact_sensitive(
                value["auth_parameters"]
            )
        )
    return out
