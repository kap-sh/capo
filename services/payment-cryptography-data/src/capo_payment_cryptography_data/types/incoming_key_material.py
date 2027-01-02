"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#IncomingKeyMaterial``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.incoming_diffie_hellman_tr31_key_block


class IncomingKeyMaterialDiffieHellmanTr31KeyBlockMember(TypedDict, closed=True):
    DiffieHellmanTr31KeyBlock: "capo_payment_cryptography_data.types.incoming_diffie_hellman_tr31_key_block.IncomingDiffieHellmanTr31KeyBlock"


IncomingKeyMaterial: TypeAlias = (
    IncomingKeyMaterialDiffieHellmanTr31KeyBlockMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IncomingKeyMaterial) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IncomingKeyMaterial: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "DiffieHellmanTr31KeyBlock" in value:
        import capo_payment_cryptography_data.types.incoming_diffie_hellman_tr31_key_block

        return {
            "DiffieHellmanTr31KeyBlock": capo_payment_cryptography_data.types.incoming_diffie_hellman_tr31_key_block._serialize_json(
                value["DiffieHellmanTr31KeyBlock"]
            )
        }
    else:
        raise SerializationError("IncomingKeyMaterial: no variant present")


def _redact_sensitive(value: IncomingKeyMaterial) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "DiffieHellmanTr31KeyBlock" in value:
        import capo_payment_cryptography_data.types.incoming_diffie_hellman_tr31_key_block

        out["DiffieHellmanTr31KeyBlock"] = (
            capo_payment_cryptography_data.types.incoming_diffie_hellman_tr31_key_block._redact_sensitive(
                value["DiffieHellmanTr31KeyBlock"]
            )
        )
    return out
