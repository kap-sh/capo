"""Generated from Smithy shape ``com.amazonaws.kiroadmin#IdentitySource``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_kiro_admin.errors import SerializationError
from capo_kiro_admin.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_kiro_admin.types.external_identity_source
    import capo_kiro_admin.types.sso_identity_source


class IdentitySourceSsoIdentitySourceMember(TypedDict, closed=True):
    ssoIdentitySource: "capo_kiro_admin.types.sso_identity_source.SSOIdentitySource"


class IdentitySourceExternalIdentitySourceMember(TypedDict, closed=True):
    externalIdentitySource: (
        "capo_kiro_admin.types.external_identity_source.ExternalIdentitySource"
    )


IdentitySource: TypeAlias = (
    IdentitySourceSsoIdentitySourceMember
    | IdentitySourceExternalIdentitySourceMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IdentitySource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdentitySource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ssoIdentitySource" in value:
        import capo_kiro_admin.types.sso_identity_source

        return {
            "ssoIdentitySource": capo_kiro_admin.types.sso_identity_source._serialize_aws_json_1_0(
                value["ssoIdentitySource"]
            )
        }
    elif "externalIdentitySource" in value:
        import capo_kiro_admin.types.external_identity_source

        return {
            "externalIdentitySource": capo_kiro_admin.types.external_identity_source._serialize_aws_json_1_0(
                value["externalIdentitySource"]
            )
        }
    else:
        raise SerializationError("IdentitySource: no variant present")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IdentitySource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdentitySource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ssoIdentitySource" in value:
        import capo_kiro_admin.types.sso_identity_source

        return {
            "ssoIdentitySource": capo_kiro_admin.types.sso_identity_source._serialize_cbor(
                value["ssoIdentitySource"]
            )
        }
    elif "externalIdentitySource" in value:
        import capo_kiro_admin.types.external_identity_source

        return {
            "externalIdentitySource": capo_kiro_admin.types.external_identity_source._serialize_cbor(
                value["externalIdentitySource"]
            )
        }
    else:
        raise SerializationError("IdentitySource: no variant present")


def _redact_sensitive(value: IdentitySource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "externalIdentitySource" in value:
        import capo_kiro_admin.types.external_identity_source

        out["externalIdentitySource"] = (
            capo_kiro_admin.types.external_identity_source._redact_sensitive(
                value["externalIdentitySource"]
            )
        )
    return out
