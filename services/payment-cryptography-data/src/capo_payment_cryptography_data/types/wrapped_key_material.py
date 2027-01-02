"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#WrappedKeyMaterial``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.ecdh_derivation_attributes
    import capo_payment_cryptography_data.types.tr31_wrapped_key_block


class WrappedKeyMaterialTr31KeyBlockMember(TypedDict, closed=True):
    Tr31KeyBlock: "capo_payment_cryptography_data.types.tr31_wrapped_key_block.Tr31WrappedKeyBlock"


class WrappedKeyMaterialDiffieHellmanSymmetricKeyMember(TypedDict, closed=True):
    DiffieHellmanSymmetricKey: "capo_payment_cryptography_data.types.ecdh_derivation_attributes.EcdhDerivationAttributes"


WrappedKeyMaterial: TypeAlias = (
    WrappedKeyMaterialTr31KeyBlockMember
    | WrappedKeyMaterialDiffieHellmanSymmetricKeyMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: WrappedKeyMaterial) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"WrappedKeyMaterial: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Tr31KeyBlock" in value:
        return {"Tr31KeyBlock": value["Tr31KeyBlock"]}
    elif "DiffieHellmanSymmetricKey" in value:
        import capo_payment_cryptography_data.types.ecdh_derivation_attributes

        return {
            "DiffieHellmanSymmetricKey": capo_payment_cryptography_data.types.ecdh_derivation_attributes._serialize_json(
                value["DiffieHellmanSymmetricKey"]
            )
        }
    else:
        raise SerializationError("WrappedKeyMaterial: no variant present")


def _redact_sensitive(value: WrappedKeyMaterial) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "Tr31KeyBlock" in value:
        out["Tr31KeyBlock"] = "*** Sensitive Data Redacted ***"
    return out
