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
def serialize_json(value: MacAlgorithmZkaVerify) -> dict:
    out: dict = {}
    import capo_payment_cryptography_data.types.zka_mac_algorithm

    out["Algorithm"] = (
        capo_payment_cryptography_data.types.zka_mac_algorithm.serialize_json(
            value["algorithm"]
        )
    )
    out["RandomValue"] = value["random_value"]
    return out


def deserialize_json(data: dict) -> MacAlgorithmZkaVerify:
    out: MacAlgorithmZkaVerify = {}  # type: ignore[typeddict-item]
    if data.get("Algorithm") is not None:
        import capo_payment_cryptography_data.types.zka_mac_algorithm

        out["algorithm"] = (
            capo_payment_cryptography_data.types.zka_mac_algorithm.deserialize_json(
                data["Algorithm"]
            )
        )
    else:
        import typing

        out["algorithm"] = typing.cast(
            "capo_payment_cryptography_data.types.zka_mac_algorithm.ZkaMacAlgorithm", ""
        )
    if data.get("RandomValue") is not None:
        out["random_value"] = data["RandomValue"]
    else:
        out["random_value"] = ""
    return out


def redact_sensitive(value: MacAlgorithmZkaVerify) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "random_value" in value:
        out["random_value"] = "*** Sensitive Data Redacted ***"
    return out
