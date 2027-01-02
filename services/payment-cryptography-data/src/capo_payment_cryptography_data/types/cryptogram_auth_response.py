"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#CryptogramAuthResponse``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payment_cryptography_data.errors import (
    SerializationError,
)
from capo_payment_cryptography_data.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.cryptogram_verification_arpc_method1
    import capo_payment_cryptography_data.types.cryptogram_verification_arpc_method2


class CryptogramAuthResponseArpcMethod1Member(TypedDict, closed=True):
    ArpcMethod1: "capo_payment_cryptography_data.types.cryptogram_verification_arpc_method1.CryptogramVerificationArpcMethod1"


class CryptogramAuthResponseArpcMethod2Member(TypedDict, closed=True):
    ArpcMethod2: "capo_payment_cryptography_data.types.cryptogram_verification_arpc_method2.CryptogramVerificationArpcMethod2"


CryptogramAuthResponse: TypeAlias = (
    CryptogramAuthResponseArpcMethod1Member
    | CryptogramAuthResponseArpcMethod2Member
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CryptogramAuthResponse) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CryptogramAuthResponse: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ArpcMethod1" in value:
        import capo_payment_cryptography_data.types.cryptogram_verification_arpc_method1

        return {
            "ArpcMethod1": capo_payment_cryptography_data.types.cryptogram_verification_arpc_method1._serialize_json(
                value["ArpcMethod1"]
            )
        }
    elif "ArpcMethod2" in value:
        import capo_payment_cryptography_data.types.cryptogram_verification_arpc_method2

        return {
            "ArpcMethod2": capo_payment_cryptography_data.types.cryptogram_verification_arpc_method2._serialize_json(
                value["ArpcMethod2"]
            )
        }
    else:
        raise SerializationError("CryptogramAuthResponse: no variant present")


def _redact_sensitive(value: CryptogramAuthResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ArpcMethod2" in value:
        import capo_payment_cryptography_data.types.cryptogram_verification_arpc_method2

        out["ArpcMethod2"] = (
            capo_payment_cryptography_data.types.cryptogram_verification_arpc_method2._redact_sensitive(
                value["ArpcMethod2"]
            )
        )
    return out
