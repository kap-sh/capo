"""Generated from Smithy shape ``com.amazonaws.glue#JWTBearerProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connector_property
    import capo_glue.types.connector_property_list
    import capo_glue.types.content_type
    import capo_glue.types.http_method


class JWTBearerProperties(TypedDict, closed=True):
    token_url: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The token endpoint URL where the JWT bearer token will be exchanged for an access token.</p>"""
    request_method: NotRequired["capo_glue.types.http_method.HTTPMethod"]
    """<p>The HTTP method to use when making JWT bearer token requests, typically POST.</p>"""
    content_type: NotRequired["capo_glue.types.content_type.ContentType"]
    """<p>The content type to use for JWT bearer token requests, such as application/x-www-form-urlencoded or application/json.</p>"""
    jwt_token: NotRequired["capo_glue.types.connector_property.ConnectorProperty"]
    """<p>The JWT token to be used in the bearer token grant flow for authentication.</p>"""
    token_url_parameters: NotRequired[
        "capo_glue.types.connector_property_list.ConnectorPropertyList"
    ]
    """<p>Additional parameters to include in token URL requests as key-value pairs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: JWTBearerProperties) -> dict:
    out: dict = {}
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
    if "jwt_token" in value:
        import capo_glue.types.connector_property

        out["JwtToken"] = capo_glue.types.connector_property._serialize_aws_json_1_1(
            value["jwt_token"]
        )
    if "token_url_parameters" in value:
        import capo_glue.types.connector_property_list

        out["TokenUrlParameters"] = (
            capo_glue.types.connector_property_list._serialize_aws_json_1_1(
                value["token_url_parameters"]
            )
        )
    return out
