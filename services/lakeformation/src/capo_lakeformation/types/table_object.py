"""Generated from Smithy shape ``com.amazonaws.lakeformation#TableObject``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.e_tag_string
    import capo_lakeformation.types.object_size
    import capo_lakeformation.types.uri


class TableObject(TypedDict, closed=True):
    uri: NotRequired["capo_lakeformation.types.uri.URI"]
    """<p>The Amazon S3 location of the object.</p>"""
    e_tag: NotRequired["capo_lakeformation.types.e_tag_string.ETagString"]
    """<p>The Amazon S3 ETag of the object. Returned by <code>GetTableObjects</code> for validation and used to identify changes to the underlying data.</p>"""
    size: "capo_lakeformation.types.object_size.ObjectSize"
    """<p>The size of the Amazon S3 object in bytes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TableObject:
    out: TableObject = {}  # type: ignore[typeddict-item]
    if data.get("Uri") is not None:
        out["uri"] = data["Uri"]
    if data.get("ETag") is not None:
        out["e_tag"] = data["ETag"]
    if data.get("Size") is not None:
        out["size"] = data["Size"]
    else:
        out["size"] = 0
    return out
