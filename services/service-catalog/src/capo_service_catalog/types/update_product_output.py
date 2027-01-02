"""Generated from Smithy shape ``com.amazonaws.servicecatalog#UpdateProductOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.product_view_detail
    import capo_service_catalog.types.tags


class UpdateProductOutput(TypedDict, closed=True):
    product_view_detail: NotRequired[
        "capo_service_catalog.types.product_view_detail.ProductViewDetail"
    ]
    """<p>Information about the product view.</p>"""
    tags: NotRequired["capo_service_catalog.types.tags.Tags"]
    """<p>Information about the tags associated with the product.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateProductOutput:
    out: UpdateProductOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProductViewDetail") is not None:
        import capo_service_catalog.types.product_view_detail

        out["product_view_detail"] = (
            capo_service_catalog.types.product_view_detail._deserialize_aws_json_1_1(
                data["ProductViewDetail"]
            )
        )
    if data.get("Tags") is not None:
        import capo_service_catalog.types.tags

        out["tags"] = capo_service_catalog.types.tags._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateProductOutput:
    out: UpdateProductOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProductViewDetail") is not None:
        import capo_service_catalog.types.product_view_detail

        out["product_view_detail"] = (
            capo_service_catalog.types.product_view_detail._deserialize_cbor(
                data["ProductViewDetail"]
            )
        )
    if data.get("Tags") is not None:
        import capo_service_catalog.types.tags

        out["tags"] = capo_service_catalog.types.tags._deserialize_cbor(data["Tags"])
    return out
