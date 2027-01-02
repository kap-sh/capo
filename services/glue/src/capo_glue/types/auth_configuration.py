"""Generated from Smithy shape ``com.amazonaws.glue#AuthConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_glue.errors import DeserializationError

if TYPE_CHECKING:
    import capo_glue.types.properties_map
    import capo_glue.types.property


class AuthConfiguration(TypedDict, closed=True):
    authentication_type: "capo_glue.types.property.Property"
    """<p>The type of authentication for a connection.</p>"""
    secret_arn: NotRequired["capo_glue.types.property.Property"]
    """<p>The Amazon Resource Name (ARN) for the Secrets Manager.</p>"""
    o_auth2_properties: NotRequired["capo_glue.types.properties_map.PropertiesMap"]
    """<p>A map of key-value pairs for the OAuth2 properties. Each value is a a <code>Property</code> object.</p>"""
    basic_authentication_properties: NotRequired[
        "capo_glue.types.properties_map.PropertiesMap"
    ]
    """<p>A map of key-value pairs for the OAuth2 properties. Each value is a a <code>Property</code> object.</p>"""
    custom_authentication_properties: NotRequired[
        "capo_glue.types.properties_map.PropertiesMap"
    ]
    """<p>A map of key-value pairs for the custom authentication properties. Each value is a a <code>Property</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AuthConfiguration:
    out: AuthConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("AuthenticationType") is not None:
        import capo_glue.types.property

        out["authentication_type"] = capo_glue.types.property._deserialize_aws_json_1_1(
            data["AuthenticationType"]
        )
    else:
        raise DeserializationError("AuthConfiguration.authentication_type required")
    if data.get("SecretArn") is not None:
        import capo_glue.types.property

        out["secret_arn"] = capo_glue.types.property._deserialize_aws_json_1_1(
            data["SecretArn"]
        )
    if data.get("OAuth2Properties") is not None:
        import capo_glue.types.properties_map

        out["o_auth2_properties"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["OAuth2Properties"]
            )
        )
    if data.get("BasicAuthenticationProperties") is not None:
        import capo_glue.types.properties_map

        out["basic_authentication_properties"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["BasicAuthenticationProperties"]
            )
        )
    if data.get("CustomAuthenticationProperties") is not None:
        import capo_glue.types.properties_map

        out["custom_authentication_properties"] = (
            capo_glue.types.properties_map._deserialize_aws_json_1_1(
                data["CustomAuthenticationProperties"]
            )
        )
    return out
