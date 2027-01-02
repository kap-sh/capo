"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#UpdateConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_verifiedpermissions.errors import SerializationError
from capo_verifiedpermissions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.update_cognito_user_pool_configuration
    import capo_verifiedpermissions.types.update_open_id_connect_configuration


class UpdateConfigurationCognitoUserPoolConfigurationMember(TypedDict, closed=True):
    cognitoUserPoolConfiguration: "capo_verifiedpermissions.types.update_cognito_user_pool_configuration.UpdateCognitoUserPoolConfiguration"


class UpdateConfigurationOpenIdConnectConfigurationMember(TypedDict, closed=True):
    openIdConnectConfiguration: "capo_verifiedpermissions.types.update_open_id_connect_configuration.UpdateOpenIdConnectConfiguration"


UpdateConfiguration: TypeAlias = (
    UpdateConfigurationCognitoUserPoolConfigurationMember
    | UpdateConfigurationOpenIdConnectConfigurationMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "cognitoUserPoolConfiguration" in value:
        import capo_verifiedpermissions.types.update_cognito_user_pool_configuration

        return {
            "cognitoUserPoolConfiguration": capo_verifiedpermissions.types.update_cognito_user_pool_configuration._serialize_aws_json_1_0(
                value["cognitoUserPoolConfiguration"]
            )
        }
    elif "openIdConnectConfiguration" in value:
        import capo_verifiedpermissions.types.update_open_id_connect_configuration

        return {
            "openIdConnectConfiguration": capo_verifiedpermissions.types.update_open_id_connect_configuration._serialize_aws_json_1_0(
                value["openIdConnectConfiguration"]
            )
        }
    else:
        raise SerializationError("UpdateConfiguration: no variant present")


def _redact_sensitive(value: UpdateConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "cognitoUserPoolConfiguration" in value:
        import capo_verifiedpermissions.types.update_cognito_user_pool_configuration

        out["cognitoUserPoolConfiguration"] = (
            capo_verifiedpermissions.types.update_cognito_user_pool_configuration._redact_sensitive(
                value["cognitoUserPoolConfiguration"]
            )
        )
    if "openIdConnectConfiguration" in value:
        import capo_verifiedpermissions.types.update_open_id_connect_configuration

        out["openIdConnectConfiguration"] = (
            capo_verifiedpermissions.types.update_open_id_connect_configuration._redact_sensitive(
                value["openIdConnectConfiguration"]
            )
        )
    return out
