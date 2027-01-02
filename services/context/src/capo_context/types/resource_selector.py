"""Generated from Smithy shape ``com.amazonaws.context#ResourceSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.path_segment_list


class ResourceSelector(TypedDict, closed=True):
    path: "capo_context.types.path_segment_list.PathSegmentList"
    """<p>Ordered hierarchy path from the root to the selected resource. Must be non-empty.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceSelector) -> dict:
    out: dict = {}
    import capo_context.types.path_segment_list

    out["path"] = capo_context.types.path_segment_list._serialize_cbor(value["path"])
    return out


def _deserialize_cbor(data: dict) -> ResourceSelector:
    out: ResourceSelector = {}  # type: ignore[typeddict-item]
    if data.get("path") is not None:
        import capo_context.types.path_segment_list

        out["path"] = capo_context.types.path_segment_list._deserialize_cbor(
            data["path"]
        )
    else:
        out["path"] = []
    return out
