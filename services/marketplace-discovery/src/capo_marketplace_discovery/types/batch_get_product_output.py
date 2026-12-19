"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetProductOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_error_list
    import capo_marketplace_discovery.types.batch_get_product_result_list


class BatchGetProductOutput(TypedDict, closed=True):
    products: "capo_marketplace_discovery.types.batch_get_product_result_list.BatchGetProductResultList"
    """<p>The products that were found. Each item matches the <code>GetProduct</code> output for that product and includes its own locale.</p>"""
    errors: "capo_marketplace_discovery.types.batch_get_error_list.BatchGetErrorList"
    """<p>Failures for individual product IDs. The list is empty when every requested product was returned. Each requested product ID appears either in <code>products</code> or in <code>errors</code>, never both.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetProductOutput) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.batch_get_product_result_list

    out["products"] = (
        capo_marketplace_discovery.types.batch_get_product_result_list.serialize_json(
            value["products"]
        )
    )
    import capo_marketplace_discovery.types.batch_get_error_list

    out["errors"] = (
        capo_marketplace_discovery.types.batch_get_error_list.serialize_json(
            value["errors"]
        )
    )
    return out


def deserialize_json(data: dict) -> BatchGetProductOutput:
    out: BatchGetProductOutput = {}  # type: ignore[typeddict-item]
    if data.get("products") is not None:
        import capo_marketplace_discovery.types.batch_get_product_result_list

        out["products"] = (
            capo_marketplace_discovery.types.batch_get_product_result_list.deserialize_json(
                data["products"]
            )
        )
    else:
        out["products"] = []
    if data.get("errors") is not None:
        import capo_marketplace_discovery.types.batch_get_error_list

        out["errors"] = (
            capo_marketplace_discovery.types.batch_get_error_list.deserialize_json(
                data["errors"]
            )
        )
    else:
        out["errors"] = []
    return out
