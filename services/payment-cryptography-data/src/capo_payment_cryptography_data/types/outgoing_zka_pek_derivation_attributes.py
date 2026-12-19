"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#OutgoingZkaPekDerivationAttributes``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.zka_random_value


class OutgoingZkaPekDerivationAttributes(TypedDict, closed=True):
    random_value: NotRequired[
        "capo_payment_cryptography_data.types.zka_random_value.ZkaRandomValue"
    ]
    """<p>Amazon Web Services Payment Cryptography generates this value. You can't specify it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: OutgoingZkaPekDerivationAttributes) -> dict:
    out: dict = {}
    if "random_value" in value:
        out["RandomValue"] = value["random_value"]
    return out


def deserialize_json(data: dict) -> OutgoingZkaPekDerivationAttributes:
    out: OutgoingZkaPekDerivationAttributes = {}  # type: ignore[typeddict-item]
    if data.get("RandomValue") is not None:
        out["random_value"] = data["RandomValue"]
    return out


def redact_sensitive(value: OutgoingZkaPekDerivationAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "random_value" in value:
        out["random_value"] = "*** Sensitive Data Redacted ***"
    return out
