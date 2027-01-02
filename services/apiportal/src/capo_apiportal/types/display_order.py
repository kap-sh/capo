"""Generated from Smithy shape ``com.amazonaws.apiportal#DisplayOrder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.contents
    import capo_apiportal.types.product_page_arn
    import capo_apiportal.types.product_page_arn_list


class DisplayOrder(TypedDict, closed=True):
    overview_page_arn: NotRequired[
        "capo_apiportal.types.product_page_arn.ProductPageArn"
    ]
    """The ARN of the product page shown as the product overview."""
    product_page_arns: NotRequired[
        "capo_apiportal.types.product_page_arn_list.ProductPageArnList"
    ]
    contents: NotRequired["capo_apiportal.types.contents.Contents"]


# --- restJson1 ser/de ---
def _serialize_json(value: DisplayOrder) -> dict:
    out: dict = {}
    if "overview_page_arn" in value:
        out["overviewPageArn"] = value["overview_page_arn"]
    if "product_page_arns" in value:
        import capo_apiportal.types.product_page_arn_list

        out["productPageArns"] = (
            capo_apiportal.types.product_page_arn_list._serialize_json(
                value["product_page_arns"]
            )
        )
    if "contents" in value:
        import capo_apiportal.types.contents

        out["contents"] = capo_apiportal.types.contents._serialize_json(
            value["contents"]
        )
    return out


def _deserialize_json(data: dict) -> DisplayOrder:
    out: DisplayOrder = {}  # type: ignore[typeddict-item]
    if data.get("overviewPageArn") is not None:
        out["overview_page_arn"] = data["overviewPageArn"]
    if data.get("productPageArns") is not None:
        import capo_apiportal.types.product_page_arn_list

        out["product_page_arns"] = (
            capo_apiportal.types.product_page_arn_list._deserialize_json(
                data["productPageArns"]
            )
        )
    if data.get("contents") is not None:
        import capo_apiportal.types.contents

        out["contents"] = capo_apiportal.types.contents._deserialize_json(
            data["contents"]
        )
    return out
