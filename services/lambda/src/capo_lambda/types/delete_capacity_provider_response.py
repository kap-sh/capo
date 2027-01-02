"""Generated from Smithy shape ``com.amazonaws.lambda#DeleteCapacityProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lambda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lambda.types.capacity_provider


class DeleteCapacityProviderResponse(TypedDict, closed=True):
    capacity_provider: "capo_lambda.types.capacity_provider.CapacityProvider"
    """<p>Information about the deleted capacity provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteCapacityProviderResponse:
    out: DeleteCapacityProviderResponse = {}  # type: ignore[typeddict-item]
    if data.get("CapacityProvider") is not None:
        import capo_lambda.types.capacity_provider

        out["capacity_provider"] = (
            capo_lambda.types.capacity_provider._deserialize_json(
                data["CapacityProvider"]
            )
        )
    else:
        raise DeserializationError(
            "DeleteCapacityProviderResponse.capacity_provider required"
        )
    return out
