"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseIndicator``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.purchase_indicator_type


class PurchaseIndicator(TypedDict, closed=True):
    indicator_type: (
        "capo_marketplace_discovery.types.purchase_indicator_type.PurchaseIndicatorType"
    )
    """<p>The type of purchase indicator.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PurchaseIndicator) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.purchase_indicator_type

    out["indicatorType"] = (
        capo_marketplace_discovery.types.purchase_indicator_type.serialize_json(
            value["indicator_type"]
        )
    )
    return out


def deserialize_json(data: dict) -> PurchaseIndicator:
    out: PurchaseIndicator = {}  # type: ignore[typeddict-item]
    if data.get("indicatorType") is not None:
        import capo_marketplace_discovery.types.purchase_indicator_type

        out["indicator_type"] = (
            capo_marketplace_discovery.types.purchase_indicator_type.deserialize_json(
                data["indicatorType"]
            )
        )
    else:
        import typing

        out["indicator_type"] = typing.cast(
            "capo_marketplace_discovery.types.purchase_indicator_type.PurchaseIndicatorType",
            "",
        )
    return out
