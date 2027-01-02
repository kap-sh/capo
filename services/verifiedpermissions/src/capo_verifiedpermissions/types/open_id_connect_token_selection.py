"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#OpenIdConnectTokenSelection``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_verifiedpermissions.errors import SerializationError
from capo_verifiedpermissions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.open_id_connect_access_token_configuration
    import capo_verifiedpermissions.types.open_id_connect_identity_token_configuration


class OpenIdConnectTokenSelectionAccessTokenOnlyMember(TypedDict, closed=True):
    accessTokenOnly: "capo_verifiedpermissions.types.open_id_connect_access_token_configuration.OpenIdConnectAccessTokenConfiguration"


class OpenIdConnectTokenSelectionIdentityTokenOnlyMember(TypedDict, closed=True):
    identityTokenOnly: "capo_verifiedpermissions.types.open_id_connect_identity_token_configuration.OpenIdConnectIdentityTokenConfiguration"


OpenIdConnectTokenSelection: TypeAlias = (
    OpenIdConnectTokenSelectionAccessTokenOnlyMember
    | OpenIdConnectTokenSelectionIdentityTokenOnlyMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpenIdConnectTokenSelection) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OpenIdConnectTokenSelection: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "accessTokenOnly" in value:
        import capo_verifiedpermissions.types.open_id_connect_access_token_configuration

        return {
            "accessTokenOnly": capo_verifiedpermissions.types.open_id_connect_access_token_configuration._serialize_aws_json_1_0(
                value["accessTokenOnly"]
            )
        }
    elif "identityTokenOnly" in value:
        import capo_verifiedpermissions.types.open_id_connect_identity_token_configuration

        return {
            "identityTokenOnly": capo_verifiedpermissions.types.open_id_connect_identity_token_configuration._serialize_aws_json_1_0(
                value["identityTokenOnly"]
            )
        }
    else:
        raise SerializationError("OpenIdConnectTokenSelection: no variant present")


def _redact_sensitive(value: OpenIdConnectTokenSelection) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "accessTokenOnly" in value:
        import capo_verifiedpermissions.types.open_id_connect_access_token_configuration

        out["accessTokenOnly"] = (
            capo_verifiedpermissions.types.open_id_connect_access_token_configuration._redact_sensitive(
                value["accessTokenOnly"]
            )
        )
    if "identityTokenOnly" in value:
        import capo_verifiedpermissions.types.open_id_connect_identity_token_configuration

        out["identityTokenOnly"] = (
            capo_verifiedpermissions.types.open_id_connect_identity_token_configuration._redact_sensitive(
                value["identityTokenOnly"]
            )
        )
    return out
