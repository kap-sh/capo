"""Generated from Smithy shape ``com.amazonaws.glue#ConnectorAuthorizationCodeProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connector_property
    import capo_glue.types.connector_property_list
    import capo_glue.types.content_type
    import capo_glue.types.http_method


class ConnectorAuthorizationCodeProperties(TypedDict, closed=True):
    authorization_code_url: NotRequired[
        "capo_glue.types.connector_property.ConnectorProperty"
    ]
    """<p>The authorization endpoint URL where users will be redirected to grant authorization.</p>"""
    authorization_code: NotRequired[
        "capo_glue.types.connector_property.ConnectorProperty"
    ]
    """<p>The authorization code received from the authorization server after user consent.</p>"""
    redirect_uri: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The redirect URI that must match the URI registered with the authorization server.</p>"""
    token_url: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The token endpoint URL where the authorization code will be exchanged for an access token.</p>"""
    request_method: NotRequired["capo_glue.types.http_method.HTTPMethod"]
    """<p>The HTTP method to use when making token exchange requests, typically POST.</p>"""
    content_type: NotRequired["capo_glue.types.content_type.ContentType"]
    """<p>The content type to use for token exchange requests, such as application/x-www-form-urlencoded or application/json.</p>"""
    client_id: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The OAuth2 client identifier provided by the authorization server.</p>"""
    client_secret: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The OAuth2 client secret provided by the authorization server.</p>"""
    scope: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The OAuth2 scope that defines the level of access requested for the authorization code flow.</p>"""
    prompt: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The OAuth2 prompt parameter that controls the authorization server's behavior during user authentication.</p>"""
    token_url_parameters: NotRequired[
        "capo_glue.types.connector_property_list.ConnectorPropertyList"
    ]
    """<p>Additional parameters to include in token URL requests as key-value pairs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConnectorAuthorizationCodeProperties) -> dict:
    out: dict = {}
    if "authorization_code_url" in value:
        import capo_glue.types.connector_property

        out["AuthorizationCodeUrl"] = (
            capo_glue.types.connector_property._serialize_aws_json_1_1(
                value["authorization_code_url"]
            )
        )
    if "authorization_code" in value:
        import capo_glue.types.connector_property

        out["AuthorizationCode"] = (
            capo_glue.types.connector_property._serialize_aws_json_1_1(
                value["authorization_code"]
            )
        )
    if "redirect_uri" in value:
        import capo_glue.types.connector_property

        out["RedirectUri"] = capo_glue.types.connector_property._serialize_aws_json_1_1(
            value["redirect_uri"]
        )
    if "token_url" in value:
        import capo_glue.types.connector_property

        out["TokenUrl"] = capo_glue.types.connector_property._serialize_aws_json_1_1(
            value["token_url"]
        )
    if "request_method" in value:
        import capo_glue.types.http_method

        out["RequestMethod"] = capo_glue.types.http_method._serialize_aws_json_1_1(
            value["request_method"]
        )
    if "content_type" in value:
        import capo_glue.types.content_type

        out["ContentType"] = capo_glue.types.content_type._serialize_aws_json_1_1(
            value["content_type"]
        )
    if "client_id" in value:
        import capo_glue.types.connector_property

        out["ClientId"] = capo_glue.types.connector_property._serialize_aws_json_1_1(
            value["client_id"]
        )
    if "client_secret" in value:
        import capo_glue.types.connector_property

        out["ClientSecret"] = (
            capo_glue.types.connector_property._serialize_aws_json_1_1(
                value["client_secret"]
            )
        )
    if "scope" in value:
        import capo_glue.types.connector_property

        out["Scope"] = capo_glue.types.connector_property._serialize_aws_json_1_1(
            value["scope"]
        )
    if "prompt" in value:
        import capo_glue.types.connector_property

        out["Prompt"] = capo_glue.types.connector_property._serialize_aws_json_1_1(
            value["prompt"]
        )
    if "token_url_parameters" in value:
        import capo_glue.types.connector_property_list

        out["TokenUrlParameters"] = (
            capo_glue.types.connector_property_list._serialize_aws_json_1_1(
                value["token_url_parameters"]
            )
        )
    return out
