"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetLFTagResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.catalog_id_string
    import capo_lakeformation.types.lf_tag_key
    import capo_lakeformation.types.tag_value_list


class GetLFTagResponse(TypedDict, closed=True):
    catalog_id: NotRequired[
        "capo_lakeformation.types.catalog_id_string.CatalogIdString"
    ]
    """<p>The identifier for the Data Catalog. By default, the account ID. The Data Catalog is the persistent metadata store. It contains database definitions, table definitions, and other control information to manage your Lake Formation environment. </p>"""
    tag_key: NotRequired["capo_lakeformation.types.lf_tag_key.LFTagKey"]
    """<p>The key-name for the LF-tag.</p>"""
    tag_values: NotRequired["capo_lakeformation.types.tag_value_list.TagValueList"]
    """<p>A list of possible values an attribute can take.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLFTagResponse:
    out: GetLFTagResponse = {}  # type: ignore[typeddict-item]
    if data.get("CatalogId") is not None:
        out["catalog_id"] = data["CatalogId"]
    if data.get("TagKey") is not None:
        out["tag_key"] = data["TagKey"]
    if data.get("TagValues") is not None:
        import capo_lakeformation.types.tag_value_list

        out["tag_values"] = capo_lakeformation.types.tag_value_list._deserialize_json(
            data["TagValues"]
        )
    return out
