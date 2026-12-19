"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#IncomingZkaPekDerivationAttributes``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography_data.types.zka_random_value


class IncomingZkaPekDerivationAttributes(TypedDict, closed=True):
    random_value: "capo_payment_cryptography_data.types.zka_random_value.ZkaRandomValue"
    """<p>The random value that you receive from the sending party to derive the incoming PIN block session key.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IncomingZkaPekDerivationAttributes) -> dict:
    out: dict = {}
    out["RandomValue"] = value["random_value"]
    return out


def deserialize_json(data: dict) -> IncomingZkaPekDerivationAttributes:
    out: IncomingZkaPekDerivationAttributes = {}  # type: ignore[typeddict-item]
    if data.get("RandomValue") is not None:
        out["random_value"] = data["RandomValue"]
    else:
        out["random_value"] = ""
    return out


def redact_sensitive(value: IncomingZkaPekDerivationAttributes) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "random_value" in value:
        out["random_value"] = "*** Sensitive Data Redacted ***"
    return out
