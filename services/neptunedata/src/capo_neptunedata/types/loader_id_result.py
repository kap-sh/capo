"""Generated from Smithy shape ``com.amazonaws.neptunedata#LoaderIdResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.string_list


class LoaderIdResult(TypedDict, closed=True):
    load_ids: NotRequired["capo_neptunedata.types.string_list.StringList"]
    """<p>A list of load IDs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LoaderIdResult:
    out: LoaderIdResult = {}  # type: ignore[typeddict-item]
    if data.get("loadIds") is not None:
        import capo_neptunedata.types.string_list

        out["load_ids"] = capo_neptunedata.types.string_list._deserialize_json(
            data["loadIds"]
        )
    return out
