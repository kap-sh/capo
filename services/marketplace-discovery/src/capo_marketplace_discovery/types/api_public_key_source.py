"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiPublicKeySource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError, SerializationError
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
def serialize_json(value: ApiPublicKeySource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ApiPublicKeySource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "jwksKeySource" in value:
        import capo_marketplace_discovery.types.api_jwks_key_source

        return {
            "jwksKeySource": capo_marketplace_discovery.types.api_jwks_key_source.serialize_json(
                value["jwksKeySource"]
            )
        }
    elif "kmsKeySource" in value:
        import capo_marketplace_discovery.types.api_kms_key_source

        return {
            "kmsKeySource": capo_marketplace_discovery.types.api_kms_key_source.serialize_json(
                value["kmsKeySource"]
            )
        }
    else:
        raise SerializationError("ApiPublicKeySource: no variant present")


def deserialize_json(data: dict) -> ApiPublicKeySource:
    if data.get("jwksKeySource") is not None:
        import capo_marketplace_discovery.types.api_jwks_key_source

        return {
            "jwksKeySource": capo_marketplace_discovery.types.api_jwks_key_source.deserialize_json(
                data["jwksKeySource"]
            )
        }
    elif data.get("kmsKeySource") is not None:
        import capo_marketplace_discovery.types.api_kms_key_source

        return {
            "kmsKeySource": capo_marketplace_discovery.types.api_kms_key_source.deserialize_json(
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
