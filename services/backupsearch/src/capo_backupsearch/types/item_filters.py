"""Generated from Smithy shape ``com.amazonaws.backupsearch#ItemFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backupsearch.types.ebs_item_filters
    import capo_backupsearch.types.s3_item_filters


class ItemFilters(TypedDict, closed=True):
    s3_item_filters: NotRequired[
        "capo_backupsearch.types.s3_item_filters.S3ItemFilters"
    ]
    """<p>This array can contain CreationTimes, ETags, ObjectKeys, Sizes, or VersionIds objects.</p>"""
    ebs_item_filters: NotRequired[
        "capo_backupsearch.types.ebs_item_filters.EBSItemFilters"
    ]
    """<p>This array can contain CreationTimes, FilePaths, LastModificationTimes, or Sizes objects.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ItemFilters) -> dict:
    out: dict = {}
    if "s3_item_filters" in value:
        import capo_backupsearch.types.s3_item_filters

        out["S3ItemFilters"] = capo_backupsearch.types.s3_item_filters._serialize_json(
            value["s3_item_filters"]
        )
    if "ebs_item_filters" in value:
        import capo_backupsearch.types.ebs_item_filters

        out["EBSItemFilters"] = (
            capo_backupsearch.types.ebs_item_filters._serialize_json(
                value["ebs_item_filters"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ItemFilters:
    out: ItemFilters = {}  # type: ignore[typeddict-item]
    if data.get("S3ItemFilters") is not None:
        import capo_backupsearch.types.s3_item_filters

        out["s3_item_filters"] = (
            capo_backupsearch.types.s3_item_filters._deserialize_json(
                data["S3ItemFilters"]
            )
        )
    if data.get("EBSItemFilters") is not None:
        import capo_backupsearch.types.ebs_item_filters

        out["ebs_item_filters"] = (
            capo_backupsearch.types.ebs_item_filters._deserialize_json(
                data["EBSItemFilters"]
            )
        )
    return out
