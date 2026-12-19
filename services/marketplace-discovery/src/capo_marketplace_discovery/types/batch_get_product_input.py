"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetProductInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_product_request_entry_list


class BatchGetProductInput(TypedDict, closed=True):
    requests: "capo_marketplace_discovery.types.batch_get_product_request_entry_list.BatchGetProductRequestEntryList"
    """<p>The products to retrieve. Each entry contains a product ID and its own locale. Product IDs must be unique within a request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetProductInput) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.batch_get_product_request_entry_list

    out["requests"] = (
        capo_marketplace_discovery.types.batch_get_product_request_entry_list.serialize_json(
            value["requests"]
        )
    )
    return out


def deserialize_json(data: dict) -> BatchGetProductInput:
    out: BatchGetProductInput = {}  # type: ignore[typeddict-item]
    if data.get("requests") is not None:
        import capo_marketplace_discovery.types.batch_get_product_request_entry_list

        out["requests"] = (
            capo_marketplace_discovery.types.batch_get_product_request_entry_list.deserialize_json(
                data["requests"]
            )
        )
    else:
        out["requests"] = []
    return out
