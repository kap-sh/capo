"""Generated from Smithy shape ``com.amazonaws.transfer#UpdateWebAppIdentityProviderDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transfer.errors import SerializationError
from capo_transfer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_transfer.types.update_web_app_identity_center_config


class UpdateWebAppIdentityProviderDetailsIdentityCenterConfigMember(
    TypedDict, closed=True
):
    IdentityCenterConfig: "capo_transfer.types.update_web_app_identity_center_config.UpdateWebAppIdentityCenterConfig"


UpdateWebAppIdentityProviderDetails: TypeAlias = (
    UpdateWebAppIdentityProviderDetailsIdentityCenterConfigMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateWebAppIdentityProviderDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateWebAppIdentityProviderDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "IdentityCenterConfig" in value:
        import capo_transfer.types.update_web_app_identity_center_config

        return {
            "IdentityCenterConfig": capo_transfer.types.update_web_app_identity_center_config._serialize_aws_json_1_1(
                value["IdentityCenterConfig"]
            )
        }
    else:
        raise SerializationError(
            "UpdateWebAppIdentityProviderDetails: no variant present"
        )
