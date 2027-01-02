"""Generated from Smithy shape ``com.amazonaws.transfer#WebAppIdentityProviderDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transfer.errors import SerializationError
from capo_transfer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_transfer.types.identity_center_config


class WebAppIdentityProviderDetailsIdentityCenterConfigMember(TypedDict, closed=True):
    IdentityCenterConfig: (
        "capo_transfer.types.identity_center_config.IdentityCenterConfig"
    )


WebAppIdentityProviderDetails: TypeAlias = (
    WebAppIdentityProviderDetailsIdentityCenterConfigMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WebAppIdentityProviderDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"WebAppIdentityProviderDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "IdentityCenterConfig" in value:
        import capo_transfer.types.identity_center_config

        return {
            "IdentityCenterConfig": capo_transfer.types.identity_center_config._serialize_aws_json_1_1(
                value["IdentityCenterConfig"]
            )
        }
    else:
        raise SerializationError("WebAppIdentityProviderDetails: no variant present")
