"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IdentityProviderConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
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
def serialize_json(value: IdentityProviderConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdentityProviderConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Oidc" in value:
        import capo_amplifygen3.types.oidc_config_output

        return {
            "Oidc": capo_amplifygen3.types.oidc_config_output.serialize_json(
                value["Oidc"]
            )
        }
    elif "IamIdentityCenter" in value:
        import capo_amplifygen3.types.iam_identity_center_config

        return {
            "IamIdentityCenter": capo_amplifygen3.types.iam_identity_center_config.serialize_json(
                value["IamIdentityCenter"]
            )
        }
    else:
        raise SerializationError("IdentityProviderConfig: no variant present")


def deserialize_json(data: dict) -> IdentityProviderConfig:
    if data.get("Oidc") is not None:
        import capo_amplifygen3.types.oidc_config_output

        return {
            "Oidc": capo_amplifygen3.types.oidc_config_output.deserialize_json(
                data["Oidc"]
            )
        }
    elif data.get("IamIdentityCenter") is not None:
        import capo_amplifygen3.types.iam_identity_center_config

        return {
            "IamIdentityCenter": capo_amplifygen3.types.iam_identity_center_config.deserialize_json(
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
