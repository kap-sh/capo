"""Generated from Smithy shape ``com.amazonaws.datazone#AuthenticationConfigurationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.authentication_type
    import capo_datazone.types.basic_authentication_credentials
    import capo_datazone.types.credential_map
    import capo_datazone.types.o_auth2_properties


class AuthenticationConfigurationInput(TypedDict, closed=True):
    authentication_type: NotRequired[
        "capo_datazone.types.authentication_type.AuthenticationType"
    ]
    """<p>The authentication type of a connection.</p>"""
    o_auth2_properties: NotRequired[
        "capo_datazone.types.o_auth2_properties.OAuth2Properties"
    ]
    """<p>The oAuth2 properties of a connection.</p>"""
    secret_arn: NotRequired["str"]
    """<p>The secret ARN of a connection.</p>"""
    kms_key_arn: NotRequired["str"]
    """<p>The KMS key ARN of a connection.</p>"""
    basic_authentication_credentials: NotRequired[
        "capo_datazone.types.basic_authentication_credentials.BasicAuthenticationCredentials"
    ]
    """<p>The basic authentication credentials of a connection.</p>"""
    custom_authentication_credentials: NotRequired[
        "capo_datazone.types.credential_map.CredentialMap"
    ]
    """<p>The custom authentication credentials of a connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuthenticationConfigurationInput) -> dict:
    out: dict = {}
    if "authentication_type" in value:
        import capo_datazone.types.authentication_type

        out["authenticationType"] = (
            capo_datazone.types.authentication_type._serialize_json(
                value["authentication_type"]
            )
        )
    if "o_auth2_properties" in value:
        import capo_datazone.types.o_auth2_properties

        out["oAuth2Properties"] = (
            capo_datazone.types.o_auth2_properties._serialize_json(
                value["o_auth2_properties"]
            )
        )
    if "secret_arn" in value:
        out["secretArn"] = value["secret_arn"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "basic_authentication_credentials" in value:
        import capo_datazone.types.basic_authentication_credentials

        out["basicAuthenticationCredentials"] = (
            capo_datazone.types.basic_authentication_credentials._serialize_json(
                value["basic_authentication_credentials"]
            )
        )
    if "custom_authentication_credentials" in value:
        import capo_datazone.types.credential_map

        out["customAuthenticationCredentials"] = (
            capo_datazone.types.credential_map._serialize_json(
                value["custom_authentication_credentials"]
            )
        )
    return out


def _redact_sensitive(value: AuthenticationConfigurationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "o_auth2_properties" in value:
        import capo_datazone.types.o_auth2_properties

        out["o_auth2_properties"] = (
            capo_datazone.types.o_auth2_properties._redact_sensitive(
                value["o_auth2_properties"]
            )
        )
    if "basic_authentication_credentials" in value:
        out["basic_authentication_credentials"] = "*** Sensitive Data Redacted ***"
    if "custom_authentication_credentials" in value:
        out["custom_authentication_credentials"] = "*** Sensitive Data Redacted ***"
    return out
