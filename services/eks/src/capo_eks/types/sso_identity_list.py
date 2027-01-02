"""Generated from Smithy shape ``com.amazonaws.eks#SsoIdentityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.sso_identity

SsoIdentityList: TypeAlias = list["capo_eks.types.sso_identity.SsoIdentity"]


# --- restJson1 ser/de ---
def _serialize_json(value: SsoIdentityList) -> list:
    import capo_eks.types.sso_identity

    out: list = []
    for item in value:
        out.append(capo_eks.types.sso_identity._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SsoIdentityList:
    import capo_eks.types.sso_identity

    out: SsoIdentityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.sso_identity._deserialize_json(item))
    return out
