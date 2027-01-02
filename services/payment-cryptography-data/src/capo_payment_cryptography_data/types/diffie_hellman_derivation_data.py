"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#DiffieHellmanDerivationData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.shared_information


class DiffieHellmanDerivationDataSharedInformationMember(TypedDict, closed=True):
    SharedInformation: (
        "capo_payment_cryptography_data.types.shared_information.SharedInformation"
    )


DiffieHellmanDerivationData: TypeAlias = (
    DiffieHellmanDerivationDataSharedInformationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: DiffieHellmanDerivationData) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DiffieHellmanDerivationData: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "SharedInformation" in value:
        return {"SharedInformation": value["SharedInformation"]}
    else:
        raise SerializationError("DiffieHellmanDerivationData: no variant present")
