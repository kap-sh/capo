"""Generated from Smithy shape ``com.amazonaws.glue#AuthenticationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.authentication_type
    import capo_glue.types.credential_broker_properties
    import capo_glue.types.kms_key_arn
    import capo_glue.types.o_auth2_properties
    import capo_glue.types.secret_arn


class AuthenticationConfiguration(TypedDict, closed=True):
    authentication_type: NotRequired[
        "capo_glue.types.authentication_type.AuthenticationType"
    ]
    """<p>A structure containing the authentication configuration.</p>"""
    secret_arn: NotRequired["capo_glue.types.secret_arn.SecretArn"]
    """<p>The secret manager ARN to store credentials.</p>"""
    kms_key_arn: NotRequired["capo_glue.types.kms_key_arn.KmsKeyArn"]
    """<p>The Amazon Resource Name (ARN) of the KMS key used to encrypt sensitive authentication information. This key is used to protect credentials and other sensitive data stored within the authentication configuration.</p>"""
    credential_broker_properties: NotRequired[
        "capo_glue.types.credential_broker_properties.CredentialBrokerProperties"
    ]
    """<p>Credential broker settings used to obtain OAuth tokens for this connection.</p>"""
    o_auth2_properties: NotRequired[
        "capo_glue.types.o_auth2_properties.OAuth2Properties"
    ]
    """<p>The properties for OAuth2 authentication.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AuthenticationConfiguration) -> dict:
    out: dict = {}
    if "authentication_type" in value:
        import capo_glue.types.authentication_type

        out["AuthenticationType"] = (
            capo_glue.types.authentication_type.serialize_aws_json_1_1(
                value["authentication_type"]
            )
        )
    if "secret_arn" in value:
        out["SecretArn"] = value["secret_arn"]
    if "kms_key_arn" in value:
        out["KmsKeyArn"] = value["kms_key_arn"]
    if "credential_broker_properties" in value:
        import capo_glue.types.credential_broker_properties

        out["CredentialBrokerProperties"] = (
            capo_glue.types.credential_broker_properties.serialize_aws_json_1_1(
                value["credential_broker_properties"]
            )
        )
    if "o_auth2_properties" in value:
        import capo_glue.types.o_auth2_properties

        out["OAuth2Properties"] = (
            capo_glue.types.o_auth2_properties.serialize_aws_json_1_1(
                value["o_auth2_properties"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AuthenticationConfiguration:
    out: AuthenticationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("AuthenticationType") is not None:
        import capo_glue.types.authentication_type

        out["authentication_type"] = (
            capo_glue.types.authentication_type.deserialize_aws_json_1_1(
                data["AuthenticationType"]
            )
        )
    if data.get("SecretArn") is not None:
        out["secret_arn"] = data["SecretArn"]
    if data.get("KmsKeyArn") is not None:
        out["kms_key_arn"] = data["KmsKeyArn"]
    if data.get("CredentialBrokerProperties") is not None:
        import capo_glue.types.credential_broker_properties

        out["credential_broker_properties"] = (
            capo_glue.types.credential_broker_properties.deserialize_aws_json_1_1(
                data["CredentialBrokerProperties"]
            )
        )
    if data.get("OAuth2Properties") is not None:
        import capo_glue.types.o_auth2_properties

        out["o_auth2_properties"] = (
            capo_glue.types.o_auth2_properties.deserialize_aws_json_1_1(
                data["OAuth2Properties"]
            )
        )
    return out
