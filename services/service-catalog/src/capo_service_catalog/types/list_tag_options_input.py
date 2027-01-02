"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ListTagOptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.list_tag_options_filters
    import capo_service_catalog.types.page_size
    import capo_service_catalog.types.page_token


class ListTagOptionsInput(TypedDict, closed=True):
    filters: NotRequired[
        "capo_service_catalog.types.list_tag_options_filters.ListTagOptionsFilters"
    ]
    """<p>The search filters. If no search filters are specified, the output includes all TagOptions.</p>"""
    page_size: NotRequired["capo_service_catalog.types.page_size.PageSize"]
    """<p>The maximum number of items to return with this call.</p>"""
    page_token: NotRequired["capo_service_catalog.types.page_token.PageToken"]
    """<p>The page token for the next set of results. To retrieve the first set of results, use null.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagOptionsInput) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_service_catalog.types.list_tag_options_filters

        out["Filters"] = (
            capo_service_catalog.types.list_tag_options_filters._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "page_size" in value:
        out["PageSize"] = value["page_size"]
    if "page_token" in value:
        out["PageToken"] = value["page_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListTagOptionsInput) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_service_catalog.types.list_tag_options_filters

        out["Filters"] = (
            capo_service_catalog.types.list_tag_options_filters._serialize_cbor(
                value["filters"]
            )
        )
    if "page_size" in value:
        out["PageSize"] = value["page_size"]
    if "page_token" in value:
        out["PageToken"] = value["page_token"]
    return out
