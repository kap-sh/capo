"""Generated from Smithy shape ``com.amazonaws.redshift#SnapshotSortingEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.snapshot_attribute_to_sort_by
    import capo_redshift.types.sort_by_order


class SnapshotSortingEntity(TypedDict, closed=True):
    attribute: NotRequired[
        "capo_redshift.types.snapshot_attribute_to_sort_by.SnapshotAttributeToSortBy"
    ]
    """<p>The category for sorting the snapshots.</p>"""
    sort_order: NotRequired["capo_redshift.types.sort_by_order.SortByOrder"]
    """<p>The order for listing the attributes.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: SnapshotSortingEntity, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "attribute" in value:
        import capo_redshift.types.snapshot_attribute_to_sort_by

        capo_redshift.types.snapshot_attribute_to_sort_by._serialize_query(
            value["attribute"], pairs, f"{key_prefix}Attribute"
        )
    if "sort_order" in value:
        import capo_redshift.types.sort_by_order

        capo_redshift.types.sort_by_order._serialize_query(
            value["sort_order"], pairs, f"{key_prefix}SortOrder"
        )
