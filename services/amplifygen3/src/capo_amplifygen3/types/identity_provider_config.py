"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IdentityProviderConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.iam_identity_center_config
    import capo_amplifygen3.types.oidc_config_output


class IdentityProviderConfigOidcMember(TypedDict, closed=True):
    Oidc: "capo_amplifygen3.types.oidc_config_output.OidcConfigOutput"


class IdentityProviderConfigIamIdentityCenterMember(TypedDict, closed=True):
    IamIdentityCenter: (
        "capo_amplifygen3.types.iam_identity_center_config.IamIdentityCenterConfig"
    )


IdentityProviderConfig: TypeAlias = (
    IdentityProviderConfigOidcMember
    | IdentityProviderConfigIamIdentityCenterMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdentityProviderConfig:
    if data.get("Oidc") is not None:
        import capo_amplifygen3.types.oidc_config_output

        return {
            "Oidc": capo_amplifygen3.types.oidc_config_output._deserialize_json(
                data["Oidc"]
            )
        }
    elif data.get("IamIdentityCenter") is not None:
        import capo_amplifygen3.types.iam_identity_center_config

        return {
            "IamIdentityCenter": capo_amplifygen3.types.iam_identity_center_config._deserialize_json(
                data["IamIdentityCenter"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("IdentityProviderConfig: no recognized variant key")
