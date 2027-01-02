"""Generated from Smithy shape ``com.amazonaws.eks#CreateAccessEntryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.access_entry


class CreateAccessEntryResponse(TypedDict, closed=True):
    access_entry: NotRequired["capo_eks.types.access_entry.AccessEntry"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateAccessEntryResponse:
    out: CreateAccessEntryResponse = {}  # type: ignore[typeddict-item]
    if data.get("accessEntry") is not None:
        import capo_eks.types.access_entry

        out["access_entry"] = capo_eks.types.access_entry._deserialize_json(
            data["accessEntry"]
        )
    return out
