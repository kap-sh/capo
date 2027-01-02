"""Generated from Smithy shape ``com.amazonaws.mgn#Checksum``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.encryption_algorithm
    import capo_mgn.types.hash


class Checksum(TypedDict, closed=True):
    encryption_algorithm: NotRequired[
        "capo_mgn.types.encryption_algorithm.EncryptionAlgorithm"
    ]
    """<p>The encryption algorithm used to generate the checksum.</p>"""
    hash: NotRequired["capo_mgn.types.hash.Hash"]
    """<p>The hash value of the checksum.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Checksum:
    out: Checksum = {}  # type: ignore[typeddict-item]
    if data.get("encryptionAlgorithm") is not None:
        out["encryption_algorithm"] = data["encryptionAlgorithm"]
    if data.get("hash") is not None:
        out["hash"] = data["hash"]
    return out
