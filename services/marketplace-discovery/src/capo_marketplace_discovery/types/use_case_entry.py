"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#UseCaseEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.use_case


class UseCaseEntry(TypedDict, closed=True):
    use_case: "capo_marketplace_discovery.types.use_case.UseCase"
    """<p>The use case details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UseCaseEntry:
    out: UseCaseEntry = {}  # type: ignore[typeddict-item]
    if data.get("useCase") is not None:
        import capo_marketplace_discovery.types.use_case

        out["use_case"] = capo_marketplace_discovery.types.use_case._deserialize_json(
            data["useCase"]
        )
    else:
        raise DeserializationError("UseCaseEntry.use_case required")
    return out
