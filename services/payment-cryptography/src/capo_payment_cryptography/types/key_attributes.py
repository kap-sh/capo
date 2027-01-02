"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_payment_cryptography.errors import DeserializationError

if TYPE_CHECKING:
    import capo_payment_cryptography.types.key_algorithm
    import capo_payment_cryptography.types.key_class
    import capo_payment_cryptography.types.key_modes_of_use
    import capo_payment_cryptography.types.key_usage


class KeyAttributes(TypedDict, closed=True):
    key_usage: "capo_payment_cryptography.types.key_usage.KeyUsage"
    """<p>The cryptographic usage of an Amazon Web Services Payment Cryptography key as deﬁned in section A.5.2 of the TR-31 spec.</p>"""
    key_class: "capo_payment_cryptography.types.key_class.KeyClass"
    """<p>The type of Amazon Web Services Payment Cryptography key to create, which determines the classiﬁcation of the cryptographic method and whether Amazon Web Services Payment Cryptography key contains a symmetric key or an asymmetric key pair.</p>"""
    key_algorithm: "capo_payment_cryptography.types.key_algorithm.KeyAlgorithm"
    """<p>The key algorithm to be use during creation of an Amazon Web Services Payment Cryptography key.</p> <p>For symmetric keys, Amazon Web Services Payment Cryptography supports <code>AES</code> and <code>TDES</code> algorithms. For asymmetric keys, Amazon Web Services Payment Cryptography supports <code>RSA</code> and <code>ECC_NIST</code> algorithms.</p>"""
    key_modes_of_use: "capo_payment_cryptography.types.key_modes_of_use.KeyModesOfUse"
    """<p>The list of cryptographic operations that you can perform using the key.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyAttributes) -> dict:
    out: dict = {}
    import capo_payment_cryptography.types.key_usage

    out["KeyUsage"] = capo_payment_cryptography.types.key_usage._serialize_aws_json_1_0(
        value["key_usage"]
    )
    import capo_payment_cryptography.types.key_class

    out["KeyClass"] = capo_payment_cryptography.types.key_class._serialize_aws_json_1_0(
        value["key_class"]
    )
    import capo_payment_cryptography.types.key_algorithm

    out["KeyAlgorithm"] = (
        capo_payment_cryptography.types.key_algorithm._serialize_aws_json_1_0(
            value["key_algorithm"]
        )
    )
    import capo_payment_cryptography.types.key_modes_of_use

    out["KeyModesOfUse"] = (
        capo_payment_cryptography.types.key_modes_of_use._serialize_aws_json_1_0(
            value["key_modes_of_use"]
        )
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> KeyAttributes:
    out: KeyAttributes = {}  # type: ignore[typeddict-item]
    if data.get("KeyUsage") is not None:
        import capo_payment_cryptography.types.key_usage

        out["key_usage"] = (
            capo_payment_cryptography.types.key_usage._deserialize_aws_json_1_0(
                data["KeyUsage"]
            )
        )
    else:
        import typing

        out["key_usage"] = typing.cast(
            "capo_payment_cryptography.types.key_usage.KeyUsage", ""
        )
    if data.get("KeyClass") is not None:
        import capo_payment_cryptography.types.key_class

        out["key_class"] = (
            capo_payment_cryptography.types.key_class._deserialize_aws_json_1_0(
                data["KeyClass"]
            )
        )
    else:
        import typing

        out["key_class"] = typing.cast(
            "capo_payment_cryptography.types.key_class.KeyClass", ""
        )
    if data.get("KeyAlgorithm") is not None:
        import capo_payment_cryptography.types.key_algorithm

        out["key_algorithm"] = (
            capo_payment_cryptography.types.key_algorithm._deserialize_aws_json_1_0(
                data["KeyAlgorithm"]
            )
        )
    else:
        import typing

        out["key_algorithm"] = typing.cast(
            "capo_payment_cryptography.types.key_algorithm.KeyAlgorithm", ""
        )
    if data.get("KeyModesOfUse") is not None:
        import capo_payment_cryptography.types.key_modes_of_use

        out["key_modes_of_use"] = (
            capo_payment_cryptography.types.key_modes_of_use._deserialize_aws_json_1_0(
                data["KeyModesOfUse"]
            )
        )
    else:
        raise DeserializationError("KeyAttributes.key_modes_of_use required")
    return out
