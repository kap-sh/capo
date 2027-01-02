"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IdentityProviderConfigRequest``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.iam_identity_center_config
    import capo_amplifygen3.types.oidc_config


class IdentityProviderConfigRequestOidcMember(TypedDict, closed=True):
    Oidc: "capo_amplifygen3.types.oidc_config.OidcConfig"


class IdentityProviderConfigRequestIamIdentityCenterMember(TypedDict, closed=True):
    IamIdentityCenter: (
        "capo_amplifygen3.types.iam_identity_center_config.IamIdentityCenterConfig"
    )


IdentityProviderConfigRequest: TypeAlias = (
    IdentityProviderConfigRequestOidcMember
    | IdentityProviderConfigRequestIamIdentityCenterMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IdentityProviderConfigRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdentityProviderConfigRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Oidc" in value:
        import capo_amplifygen3.types.oidc_config

        return {
            "Oidc": capo_amplifygen3.types.oidc_config._serialize_json(value["Oidc"])
        }
    elif "IamIdentityCenter" in value:
        import capo_amplifygen3.types.iam_identity_center_config

        return {
            "IamIdentityCenter": capo_amplifygen3.types.iam_identity_center_config._serialize_json(
                value["IamIdentityCenter"]
            )
        }
    else:
        raise SerializationError("IdentityProviderConfigRequest: no variant present")


def _redact_sensitive(value: IdentityProviderConfigRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "Oidc" in value:
        import capo_amplifygen3.types.oidc_config

        out["Oidc"] = capo_amplifygen3.types.oidc_config._redact_sensitive(
            value["Oidc"]
        )
    return out
