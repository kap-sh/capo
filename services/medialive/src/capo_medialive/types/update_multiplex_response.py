"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateMultiplexResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.multiplex


class UpdateMultiplexResponse(TypedDict, closed=True):
    multiplex: NotRequired["capo_medialive.types.multiplex.Multiplex"]
    """The updated multiplex."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateMultiplexResponse:
    out: UpdateMultiplexResponse = {}  # type: ignore[typeddict-item]
    if data.get("multiplex") is not None:
        import capo_medialive.types.multiplex

        out["multiplex"] = capo_medialive.types.multiplex._deserialize_json(
            data["multiplex"]
        )
    return out
