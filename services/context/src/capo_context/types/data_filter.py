"""Generated from Smithy shape ``com.amazonaws.context#DataFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.filter_list


class DataFilter(TypedDict, closed=True):
    filters: NotRequired["capo_context.types.filter_list.FilterList"]
    """<p>The filters. An asset matches if it matches at least one filter in the list. If the list is absent or empty, every asset matches.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DataFilter) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_context.types.filter_list

        out["filters"] = capo_context.types.filter_list._serialize_cbor(
            value["filters"]
        )
    return out


def _deserialize_cbor(data: dict) -> DataFilter:
    out: DataFilter = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_context.types.filter_list

        out["filters"] = capo_context.types.filter_list._deserialize_cbor(
            data["filters"]
        )
    return out
