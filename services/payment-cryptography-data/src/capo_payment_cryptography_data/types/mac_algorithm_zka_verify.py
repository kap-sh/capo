"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#MacAlgorithmZkaVerify``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.zka_mac_algorithm
    import capo_payment_cryptography_data.types.zka_random_value


class MacAlgorithmZkaVerify(TypedDict, closed=True):
    algorithm: "capo_payment_cryptography_data.types.zka_mac_algorithm.ZkaMacAlgorithm"
    """<p>The encryption algorithm for MAC verification.</p>"""
    random_value: "capo_payment_cryptography_data.types.zka_random_value.ZkaRandomValue"
    """<p>The random value that you receive from the generating party to derive the MAC session key.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MacAlgorithmZkaVerify) -> dict:
    out: dict = {}
    import capo_payment_cryptography_data.types.zka_mac_algorithm

    out["Algorithm"] = (
        capo_payment_cryptography_data.types.zka_mac_algorithm._serialize_json(
            value["algorithm"]
        )
    )
    out["RandomValue"] = value["random_value"]
    return out


def _redact_sensitive(value: MacAlgorithmZkaVerify) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "random_value" in value:
        out["random_value"] = "*** Sensitive Data Redacted ***"
    return out
