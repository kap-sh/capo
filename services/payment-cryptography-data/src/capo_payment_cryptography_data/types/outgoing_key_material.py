"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#OutgoingKeyMaterial``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.outgoing_tr31_key_block


class OutgoingKeyMaterialTr31KeyBlockMember(TypedDict, closed=True):
    Tr31KeyBlock: "capo_payment_cryptography_data.types.outgoing_tr31_key_block.OutgoingTr31KeyBlock"


OutgoingKeyMaterial: TypeAlias = (
    OutgoingKeyMaterialTr31KeyBlockMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: OutgoingKeyMaterial) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OutgoingKeyMaterial: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Tr31KeyBlock" in value:
        import capo_payment_cryptography_data.types.outgoing_tr31_key_block

        return {
            "Tr31KeyBlock": capo_payment_cryptography_data.types.outgoing_tr31_key_block._serialize_json(
                value["Tr31KeyBlock"]
            )
        }
    else:
        raise SerializationError("OutgoingKeyMaterial: no variant present")
