"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductPageSummaryNoBody``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_apiportal.types.page_title
    import capo_apiportal.types.product_page_arn
    import capo_apiportal.types.product_page_id


class ProductPageSummaryNoBody(TypedDict, closed=True):
    product_page_id: "capo_apiportal.types.product_page_id.ProductPageId"
    """The identifier of the product page."""
    product_page_arn: "capo_apiportal.types.product_page_arn.ProductPageArn"
    """The ARN of the product page."""
    page_title: "capo_apiportal.types.page_title.PageTitle"
    """The page title."""
    updated_at: "datetime.datetime"
    """When the resource was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: ProductPageSummaryNoBody) -> dict:
    out: dict = {}
    out["productPageId"] = value["product_page_id"]
    out["productPageArn"] = value["product_page_arn"]
    out["pageTitle"] = value["page_title"]
    import capo_apiportal.types._prelude.timestamp

    out["updatedAt"] = capo_apiportal.types._prelude.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> ProductPageSummaryNoBody:
    out: ProductPageSummaryNoBody = {}  # type: ignore[typeddict-item]
    if data.get("productPageId") is not None:
        out["product_page_id"] = data["productPageId"]
    else:
        out["product_page_id"] = ""
    if data.get("productPageArn") is not None:
        out["product_page_arn"] = data["productPageArn"]
    else:
        out["product_page_arn"] = ""
    if data.get("pageTitle") is not None:
        out["page_title"] = data["pageTitle"]
    else:
        out["page_title"] = ""
    if data.get("updatedAt") is not None:
        import capo_apiportal.types._prelude.timestamp

        out["updated_at"] = capo_apiportal.types._prelude.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
