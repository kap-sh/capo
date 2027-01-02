"""Generated from Smithy shape ``com.amazonaws.eks#UpdateAccessEntryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.access_entry


class UpdateAccessEntryResponse(TypedDict, closed=True):
    access_entry: NotRequired["capo_eks.types.access_entry.AccessEntry"]
    """<p>The ARN of the IAM principal for the <code>AccessEntry</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAccessEntryResponse:
    out: UpdateAccessEntryResponse = {}  # type: ignore[typeddict-item]
    if data.get("accessEntry") is not None:
        import capo_eks.types.access_entry

        out["access_entry"] = capo_eks.types.access_entry._deserialize_json(
            data["accessEntry"]
        )
    return out
