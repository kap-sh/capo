"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#MacAlgorithmZkaGenerate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.zka_mac_algorithm
    import capo_payment_cryptography_data.types.zka_random_value


class MacAlgorithmZkaGenerate(TypedDict, closed=True):
    algorithm: "capo_payment_cryptography_data.types.zka_mac_algorithm.ZkaMacAlgorithm"
    """<p>The encryption algorithm for MAC generation.</p>"""
    random_value: NotRequired[
        "capo_payment_cryptography_data.types.zka_random_value.ZkaRandomValue"
    ]
    """<p>The random value to derive the MAC session key. If no value is provided, Amazon Web Services Payment Cryptography generates one and returns it in the response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MacAlgorithmZkaGenerate) -> dict:
    out: dict = {}
    import capo_payment_cryptography_data.types.zka_mac_algorithm

    out["Algorithm"] = (
        capo_payment_cryptography_data.types.zka_mac_algorithm._serialize_json(
            value["algorithm"]
        )
    )
    if "random_value" in value:
        out["RandomValue"] = value["random_value"]
    return out


def _redact_sensitive(value: MacAlgorithmZkaGenerate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "random_value" in value:
        out["random_value"] = "*** Sensitive Data Redacted ***"
    return out
