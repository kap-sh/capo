"""Generated from Smithy shape ``com.amazonaws.context#TrustedIdentitySource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_context.errors import DeserializationError, SerializationError
from capo_context.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_context.types.iam_identity_provider_arn
    import capo_context.types.identity_store_arn


class TrustedIdentitySourceIdentityStoreArnMember(TypedDict, closed=True):
    identityStoreArn: "capo_context.types.identity_store_arn.IdentityStoreArn"


class TrustedIdentitySourceIdentityProviderArnMember(TypedDict, closed=True):
    identityProviderArn: (
        "capo_context.types.iam_identity_provider_arn.IamIdentityProviderArn"
    )


TrustedIdentitySource: TypeAlias = (
    TrustedIdentitySourceIdentityStoreArnMember
    | TrustedIdentitySourceIdentityProviderArnMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TrustedIdentitySource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TrustedIdentitySource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "identityStoreArn" in value:
        return {"identityStoreArn": value["identityStoreArn"]}
    elif "identityProviderArn" in value:
        return {"identityProviderArn": value["identityProviderArn"]}
    else:
        raise SerializationError("TrustedIdentitySource: no variant present")


def _deserialize_cbor(data: dict) -> TrustedIdentitySource:
    if data.get("identityStoreArn") is not None:
        return {"identityStoreArn": data["identityStoreArn"]}
    elif data.get("identityProviderArn") is not None:
        return {"identityProviderArn": data["identityProviderArn"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TrustedIdentitySource: no recognized variant key")
