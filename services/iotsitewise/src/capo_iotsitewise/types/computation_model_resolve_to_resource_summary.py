"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputationModelResolveToResourceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.resolve_to


class ComputationModelResolveToResourceSummary(TypedDict, closed=True):
    resolve_to: NotRequired["capo_iotsitewise.types.resolve_to.ResolveTo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComputationModelResolveToResourceSummary:
    out: ComputationModelResolveToResourceSummary = {}  # type: ignore[typeddict-item]
    if data.get("resolveTo") is not None:
        import capo_iotsitewise.types.resolve_to

        out["resolve_to"] = capo_iotsitewise.types.resolve_to._deserialize_json(
            data["resolveTo"]
        )
    return out
