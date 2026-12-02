"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountSort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.sort_order
    import capo_partnercentral_selling.types.sortable_field


class CustomerAccountSort(TypedDict, closed=True):
    sort_by: "capo_partnercentral_selling.types.sortable_field.SortableField"
    """<p>The field to sort the results by.</p>"""
    sort_order: "capo_partnercentral_selling.types.sort_order.SortOrder"
    """<p>The direction of the sort, either ascending or descending.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CustomerAccountSort) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.sortable_field

    out["SortBy"] = (
        capo_partnercentral_selling.types.sortable_field.serialize_aws_json_1_0(
            value["sort_by"]
        )
    )
    import capo_partnercentral_selling.types.sort_order

    out["SortOrder"] = (
        capo_partnercentral_selling.types.sort_order.serialize_aws_json_1_0(
            value["sort_order"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> CustomerAccountSort:
    out: CustomerAccountSort = {}  # type: ignore[typeddict-item]
    if data.get("SortBy") is not None:
        import capo_partnercentral_selling.types.sortable_field

        out["sort_by"] = (
            capo_partnercentral_selling.types.sortable_field.deserialize_aws_json_1_0(
                data["SortBy"]
            )
        )
    else:
        import typing

        out["sort_by"] = typing.cast(
            "capo_partnercentral_selling.types.sortable_field.SortableField", ""
        )
    if data.get("SortOrder") is not None:
        import capo_partnercentral_selling.types.sort_order

        out["sort_order"] = (
            capo_partnercentral_selling.types.sort_order.deserialize_aws_json_1_0(
                data["SortOrder"]
            )
        )
    else:
        import typing

        out["sort_order"] = typing.cast(
            "capo_partnercentral_selling.types.sort_order.SortOrder", ""
        )
    return out
