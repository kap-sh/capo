"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiPublicKeySource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError
from capo_marketplace_discovery.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_jwks_key_source
    import capo_marketplace_discovery.types.api_kms_key_source


class ApiPublicKeySourceJwksKeySourceMember(TypedDict, closed=True):
    jwksKeySource: (
        "capo_marketplace_discovery.types.api_jwks_key_source.ApiJwksKeySource"
    )


class ApiPublicKeySourceKmsKeySourceMember(TypedDict, closed=True):
    kmsKeySource: "capo_marketplace_discovery.types.api_kms_key_source.ApiKmsKeySource"


ApiPublicKeySource: TypeAlias = (
    ApiPublicKeySourceJwksKeySourceMember
    | ApiPublicKeySourceKmsKeySourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiPublicKeySource:
    if data.get("jwksKeySource") is not None:
        import capo_marketplace_discovery.types.api_jwks_key_source

        return {
            "jwksKeySource": capo_marketplace_discovery.types.api_jwks_key_source._deserialize_json(
                data["jwksKeySource"]
            )
        }
    elif data.get("kmsKeySource") is not None:
        import capo_marketplace_discovery.types.api_kms_key_source

        return {
            "kmsKeySource": capo_marketplace_discovery.types.api_kms_key_source._deserialize_json(
                data["kmsKeySource"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ApiPublicKeySource: no recognized variant key")
