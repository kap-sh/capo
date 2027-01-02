"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#UpdateConnectionOAuthRequestParameters``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.connection_http_parameters
    import capo_cloudwatch_events.types.connection_o_auth_http_method
    import capo_cloudwatch_events.types.https_endpoint
    import capo_cloudwatch_events.types.update_connection_o_auth_client_request_parameters


class UpdateConnectionOAuthRequestParameters(TypedDict, closed=True):
    client_parameters: NotRequired[
        "capo_cloudwatch_events.types.update_connection_o_auth_client_request_parameters.UpdateConnectionOAuthClientRequestParameters"
    ]
    """<p>A <code>UpdateConnectionOAuthClientRequestParameters</code> object that contains the client parameters to use for the connection when OAuth is specified as the authorization type.</p>"""
    authorization_endpoint: NotRequired[
        "capo_cloudwatch_events.types.https_endpoint.HttpsEndpoint"
    ]
    """<p>The URL to the authorization endpoint when OAuth is specified as the authorization type.</p>"""
    http_method: NotRequired[
        "capo_cloudwatch_events.types.connection_o_auth_http_method.ConnectionOAuthHttpMethod"
    ]
    """<p>The method used to connect to the HTTP endpoint.</p>"""
    o_auth_http_parameters: NotRequired[
        "capo_cloudwatch_events.types.connection_http_parameters.ConnectionHttpParameters"
    ]
    """<p>The additional HTTP parameters used for the OAuth authorization request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateConnectionOAuthRequestParameters) -> dict:
    out: dict = {}
    if "client_parameters" in value:
        import capo_cloudwatch_events.types.update_connection_o_auth_client_request_parameters

        out["ClientParameters"] = (
            capo_cloudwatch_events.types.update_connection_o_auth_client_request_parameters._serialize_aws_json_1_1(
                value["client_parameters"]
            )
        )
    if "authorization_endpoint" in value:
        out["AuthorizationEndpoint"] = value["authorization_endpoint"]
    if "http_method" in value:
        import capo_cloudwatch_events.types.connection_o_auth_http_method

        out["HttpMethod"] = (
            capo_cloudwatch_events.types.connection_o_auth_http_method._serialize_aws_json_1_1(
                value["http_method"]
            )
        )
    if "o_auth_http_parameters" in value:
        import capo_cloudwatch_events.types.connection_http_parameters

        out["OAuthHttpParameters"] = (
            capo_cloudwatch_events.types.connection_http_parameters._serialize_aws_json_1_1(
                value["o_auth_http_parameters"]
            )
        )
    return out


def _redact_sensitive(value: UpdateConnectionOAuthRequestParameters) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_parameters" in value:
        import capo_cloudwatch_events.types.update_connection_o_auth_client_request_parameters

        out["client_parameters"] = (
            capo_cloudwatch_events.types.update_connection_o_auth_client_request_parameters._redact_sensitive(
                value["client_parameters"]
            )
        )
    if "o_auth_http_parameters" in value:
        import capo_cloudwatch_events.types.connection_http_parameters

        out["o_auth_http_parameters"] = (
            capo_cloudwatch_events.types.connection_http_parameters._redact_sensitive(
                value["o_auth_http_parameters"]
            )
        )
    return out
