"""Generated from Smithy shape ``com.amazonaws.mailmanager#IngressPointConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_mailmanager.errors import SerializationError
from capo_mailmanager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mailmanager.types.secret_arn
    import capo_mailmanager.types.smtp_password
    import capo_mailmanager.types.tls_auth_configuration


class IngressPointConfigurationSmtpPasswordMember(TypedDict, closed=True):
    SmtpPassword: "capo_mailmanager.types.smtp_password.SmtpPassword"


class IngressPointConfigurationSecretArnMember(TypedDict, closed=True):
    SecretArn: "capo_mailmanager.types.secret_arn.SecretArn"


class IngressPointConfigurationTlsAuthConfigurationMember(TypedDict, closed=True):
    TlsAuthConfiguration: (
        "capo_mailmanager.types.tls_auth_configuration.TlsAuthConfiguration"
    )


IngressPointConfiguration: TypeAlias = (
    IngressPointConfigurationSmtpPasswordMember
    | IngressPointConfigurationSecretArnMember
    | IngressPointConfigurationTlsAuthConfigurationMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IngressPointConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IngressPointConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SmtpPassword" in value:
        return {"SmtpPassword": value["SmtpPassword"]}
    elif "SecretArn" in value:
        return {"SecretArn": value["SecretArn"]}
    elif "TlsAuthConfiguration" in value:
        import capo_mailmanager.types.tls_auth_configuration

        return {
            "TlsAuthConfiguration": capo_mailmanager.types.tls_auth_configuration._serialize_aws_json_1_0(
                value["TlsAuthConfiguration"]
            )
        }
    else:
        raise SerializationError("IngressPointConfiguration: no variant present")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IngressPointConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IngressPointConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SmtpPassword" in value:
        return {"SmtpPassword": value["SmtpPassword"]}
    elif "SecretArn" in value:
        return {"SecretArn": value["SecretArn"]}
    elif "TlsAuthConfiguration" in value:
        import capo_mailmanager.types.tls_auth_configuration

        return {
            "TlsAuthConfiguration": capo_mailmanager.types.tls_auth_configuration._serialize_cbor(
                value["TlsAuthConfiguration"]
            )
        }
    else:
        raise SerializationError("IngressPointConfiguration: no variant present")


def _redact_sensitive(value: IngressPointConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "SmtpPassword" in value:
        out["SmtpPassword"] = "*** Sensitive Data Redacted ***"
    if "TlsAuthConfiguration" in value:
        import capo_mailmanager.types.tls_auth_configuration

        out["TlsAuthConfiguration"] = (
            capo_mailmanager.types.tls_auth_configuration._redact_sensitive(
                value["TlsAuthConfiguration"]
            )
        )
    return out
