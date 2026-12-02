"""Generated from Smithy shape ``com.amazonaws.acm#SearchInventoryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_filter_statement
    import capo_acm.types.inventory_sort_order
    import capo_acm.types.sort_field


class SearchInventoryInput(TypedDict, closed=True):
    filter: NotRequired[
        "capo_acm.types.inventory_filter_statement.InventoryFilterStatement"
    ]
    """Which certificates to return. Omit it to return every certificate."""
    sort_by: NotRequired["capo_acm.types.sort_field.SortField"]
    """The field to sort by. Defaults to NOT_AFTER."""
    sort_order: NotRequired["capo_acm.types.inventory_sort_order.InventorySortOrder"]
    """The sort direction. Defaults to DESCENDING."""
    max_results: NotRequired["int"]
    """The maximum number of certificates to return, 1 to 100. Defaults to 25."""
    next_token: NotRequired["str"]
    """The NextToken from the previous response, to read the next page."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SearchInventoryInput) -> dict:
    out: dict = {}
    if "filter" in value:
        import capo_acm.types.inventory_filter_statement

        out["Filter"] = (
            capo_acm.types.inventory_filter_statement.serialize_aws_json_1_1(
                value["filter"]
            )
        )
    if "sort_by" in value:
        import capo_acm.types.sort_field

        out["SortBy"] = capo_acm.types.sort_field.serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_acm.types.inventory_sort_order

        out["SortOrder"] = capo_acm.types.inventory_sort_order.serialize_aws_json_1_1(
            value["sort_order"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SearchInventoryInput:
    out: SearchInventoryInput = {}  # type: ignore[typeddict-item]
    if data.get("Filter") is not None:
        import capo_acm.types.inventory_filter_statement

        out["filter"] = (
            capo_acm.types.inventory_filter_statement.deserialize_aws_json_1_1(
                data["Filter"]
            )
        )
    if data.get("SortBy") is not None:
        import capo_acm.types.sort_field

        out["sort_by"] = capo_acm.types.sort_field.deserialize_aws_json_1_1(
            data["SortBy"]
        )
    if data.get("SortOrder") is not None:
        import capo_acm.types.inventory_sort_order

        out["sort_order"] = (
            capo_acm.types.inventory_sort_order.deserialize_aws_json_1_1(
                data["SortOrder"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
