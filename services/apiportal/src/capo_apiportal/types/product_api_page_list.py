"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductApiPageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.product_api_page_summary_no_body

ProductApiPageList: TypeAlias = list[
    "capo_apiportal.types.product_api_page_summary_no_body.ProductApiPageSummaryNoBody"
]


# --- restJson1 ser/de ---
def serialize_json(value: ProductApiPageList) -> list:
    import capo_apiportal.types.product_api_page_summary_no_body

    out: list = []
    for item in value:
        out.append(
            capo_apiportal.types.product_api_page_summary_no_body.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> ProductApiPageList:
    import capo_apiportal.types.product_api_page_summary_no_body

    out: ProductApiPageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apiportal.types.product_api_page_summary_no_body.deserialize_json(item)
        )
    return out
