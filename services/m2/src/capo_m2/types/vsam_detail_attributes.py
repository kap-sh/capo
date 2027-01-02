"""Generated from Smithy shape ``com.amazonaws.m2#VsamDetailAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.alternate_key_list
    import capo_m2.types.boolean
    import capo_m2.types.primary_key
    import capo_m2.types.string20


class VsamDetailAttributes(TypedDict, closed=True):
    encoding: NotRequired["capo_m2.types.string20.String20"]
    """<p>The character set used by the data set. Can be ASCII, EBCDIC, or unknown.</p>"""
    record_format: NotRequired["capo_m2.types.string20.String20"]
    """<p>The record format of the data set.</p>"""
    compressed: NotRequired["capo_m2.types.boolean.Boolean"]
    """<p>Indicates whether indexes for this dataset are stored as compressed values. If you have a large data set (typically &gt; 100 Mb), consider setting this flag to True.</p>"""
    cache_at_startup: NotRequired["capo_m2.types.boolean.Boolean"]
    """<p>If set to True, enforces loading the data set into cache before it’s used by the application.</p>"""
    primary_key: NotRequired["capo_m2.types.primary_key.PrimaryKey"]
    """<p>The primary key of the data set.</p>"""
    alternate_keys: NotRequired["capo_m2.types.alternate_key_list.AlternateKeyList"]
    """<p>The alternate key definitions, if any. A legacy dataset might not have any alternate key defined, but if those alternate keys definitions exist, provide them as some applications will make use of them.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VsamDetailAttributes:
    out: VsamDetailAttributes = {}  # type: ignore[typeddict-item]
    if data.get("encoding") is not None:
        out["encoding"] = data["encoding"]
    if data.get("recordFormat") is not None:
        out["record_format"] = data["recordFormat"]
    if data.get("compressed") is not None:
        out["compressed"] = data["compressed"]
    if data.get("cacheAtStartup") is not None:
        out["cache_at_startup"] = data["cacheAtStartup"]
    if data.get("primaryKey") is not None:
        import capo_m2.types.primary_key

        out["primary_key"] = capo_m2.types.primary_key._deserialize_json(
            data["primaryKey"]
        )
    if data.get("alternateKeys") is not None:
        import capo_m2.types.alternate_key_list

        out["alternate_keys"] = capo_m2.types.alternate_key_list._deserialize_json(
            data["alternateKeys"]
        )
    return out
