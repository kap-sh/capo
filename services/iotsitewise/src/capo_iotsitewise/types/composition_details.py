"""Generated from Smithy shape ``com.amazonaws.iotsitewise#CompositionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.composition_relationship


class CompositionDetails(TypedDict, closed=True):
    composition_relationship: NotRequired[
        "capo_iotsitewise.types.composition_relationship.CompositionRelationship"
    ]
    """<p>An array detailing the composition relationship for this composite model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompositionDetails:
    out: CompositionDetails = {}  # type: ignore[typeddict-item]
    if data.get("compositionRelationship") is not None:
        import capo_iotsitewise.types.composition_relationship

        out["composition_relationship"] = (
            capo_iotsitewise.types.composition_relationship._deserialize_json(
                data["compositionRelationship"]
            )
        )
    return out
