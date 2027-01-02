"""Generated from Smithy shape ``com.amazonaws.lakeformation#AddLFTagsToResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.lf_tags_list
    import capo_lakeformation.types.resource


class AddLFTagsToResourceRequest(TypedDict, closed=True):
    catalog_id: NotRequired[
        "capo_lakeformation.types.catalog_id_string.CatalogIdString"
    ]
    """<p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>"""
    resource: "capo_lakeformation.types.resource.Resource"
    """<p>The database, table, or column resource to which to attach an LF-tag.</p>"""
    lf_tags: "capo_lakeformation.types.lf_tags_list.LFTagsList"
    """<p>The LF-tags to attach to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddLFTagsToResourceRequest) -> dict:
    out: dict = {}
    if "catalog_id" in value:
        out["CatalogId"] = value["catalog_id"]
    import capo_lakeformation.types.resource

    out["Resource"] = capo_lakeformation.types.resource._serialize_json(
        value["resource"]
    )
    import capo_lakeformation.types.lf_tags_list

    out["LFTags"] = capo_lakeformation.types.lf_tags_list._serialize_json(
        value["lf_tags"]
    )
    return out
