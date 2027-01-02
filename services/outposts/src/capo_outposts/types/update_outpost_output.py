"""Generated from Smithy shape ``com.amazonaws.outposts#UpdateOutpostOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.outpost


class UpdateOutpostOutput(TypedDict, closed=True):
    outpost: NotRequired["capo_outposts.types.outpost.Outpost"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateOutpostOutput:
    out: UpdateOutpostOutput = {}  # type: ignore[typeddict-item]
    if data.get("Outpost") is not None:
        import capo_outposts.types.outpost

        out["outpost"] = capo_outposts.types.outpost._deserialize_json(data["Outpost"])
    return out
