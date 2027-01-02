"""Generated from Smithy shape ``com.amazonaws.amplifybackend#BackendAPIConflictResolution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.resolution_strategy


class BackendAPIConflictResolution(TypedDict, closed=True):
    resolution_strategy: NotRequired[
        "capo_amplifybackend.types.resolution_strategy.ResolutionStrategy"
    ]
    """<p>The strategy for conflict resolution.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BackendAPIConflictResolution) -> dict:
    out: dict = {}
    if "resolution_strategy" in value:
        import capo_amplifybackend.types.resolution_strategy

        out["resolutionStrategy"] = (
            capo_amplifybackend.types.resolution_strategy._serialize_json(
                value["resolution_strategy"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BackendAPIConflictResolution:
    out: BackendAPIConflictResolution = {}  # type: ignore[typeddict-item]
    if data.get("resolutionStrategy") is not None:
        import capo_amplifybackend.types.resolution_strategy

        out["resolution_strategy"] = (
            capo_amplifybackend.types.resolution_strategy._deserialize_json(
                data["resolutionStrategy"]
            )
        )
    return out
