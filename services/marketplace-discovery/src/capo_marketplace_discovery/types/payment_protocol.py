"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PaymentProtocol``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.payment_protocol_type


class PaymentProtocol(TypedDict, closed=True):
    payment_protocol_type: (
        "capo_marketplace_discovery.types.payment_protocol_type.PaymentProtocolType"
    )
    """<p>The machine-readable value of the payment protocol.</p>"""
    display_name: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The human-readable name of the payment protocol.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PaymentProtocol) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.payment_protocol_type

    out["paymentProtocolType"] = (
        capo_marketplace_discovery.types.payment_protocol_type.serialize_json(
            value["payment_protocol_type"]
        )
    )
    out["displayName"] = value["display_name"]
    return out


def deserialize_json(data: dict) -> PaymentProtocol:
    out: PaymentProtocol = {}  # type: ignore[typeddict-item]
    if data.get("paymentProtocolType") is not None:
        import capo_marketplace_discovery.types.payment_protocol_type

        out["payment_protocol_type"] = (
            capo_marketplace_discovery.types.payment_protocol_type.deserialize_json(
                data["paymentProtocolType"]
            )
        )
    else:
        import typing

        out["payment_protocol_type"] = typing.cast(
            "capo_marketplace_discovery.types.payment_protocol_type.PaymentProtocolType",
            "",
        )
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    return out
