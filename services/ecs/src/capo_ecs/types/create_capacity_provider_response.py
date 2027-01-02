"""Generated from Smithy shape ``com.amazonaws.ecs#CreateCapacityProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.capacity_provider


class CreateCapacityProviderResponse(TypedDict, closed=True):
    capacity_provider: NotRequired["capo_ecs.types.capacity_provider.CapacityProvider"]
    """<p>The full description of the new capacity provider.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCapacityProviderResponse:
    out: CreateCapacityProviderResponse = {}  # type: ignore[typeddict-item]
    if data.get("capacityProvider") is not None:
        import capo_ecs.types.capacity_provider

        out["capacity_provider"] = (
            capo_ecs.types.capacity_provider._deserialize_aws_json_1_1(
                data["capacityProvider"]
            )
        )
    return out
