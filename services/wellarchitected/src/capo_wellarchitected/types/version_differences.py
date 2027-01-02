"""Generated from Smithy shape ``com.amazonaws.wellarchitected#VersionDifferences``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.pillar_differences


class VersionDifferences(TypedDict, closed=True):
    pillar_differences: NotRequired[
        "capo_wellarchitected.types.pillar_differences.PillarDifferences"
    ]
    """<p>The differences between the base and latest versions of the lens.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VersionDifferences:
    out: VersionDifferences = {}  # type: ignore[typeddict-item]
    if data.get("PillarDifferences") is not None:
        import capo_wellarchitected.types.pillar_differences

        out["pillar_differences"] = (
            capo_wellarchitected.types.pillar_differences._deserialize_json(
                data["PillarDifferences"]
            )
        )
    return out
