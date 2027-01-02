"""Generated from Smithy shape ``com.amazonaws.transfer#DescribedWebAppIdentityProviderDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transfer.errors import DeserializationError
from capo_transfer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_transfer.types.described_identity_center_config


class DescribedWebAppIdentityProviderDetailsIdentityCenterConfigMember(
    TypedDict, closed=True
):
    IdentityCenterConfig: "capo_transfer.types.described_identity_center_config.DescribedIdentityCenterConfig"


DescribedWebAppIdentityProviderDetails: TypeAlias = (
    DescribedWebAppIdentityProviderDetailsIdentityCenterConfigMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribedWebAppIdentityProviderDetails:
    if data.get("IdentityCenterConfig") is not None:
        import capo_transfer.types.described_identity_center_config

        return {
            "IdentityCenterConfig": capo_transfer.types.described_identity_center_config._deserialize_aws_json_1_1(
                data["IdentityCenterConfig"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "DescribedWebAppIdentityProviderDetails: no recognized variant key"
        )
