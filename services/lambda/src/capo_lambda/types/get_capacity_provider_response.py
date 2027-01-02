"""Generated from Smithy shape ``com.amazonaws.lambda#GetCapacityProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_lambda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lambda.types.capacity_provider


class GetCapacityProviderResponse(TypedDict, closed=True):
    capacity_provider: "capo_lambda.types.capacity_provider.CapacityProvider"
    """<p>Information about the capacity provider, including its configuration and current state.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCapacityProviderResponse:
    out: GetCapacityProviderResponse = {}  # type: ignore[typeddict-item]
    if data.get("CapacityProvider") is not None:
        import capo_lambda.types.capacity_provider

        out["capacity_provider"] = (
            capo_lambda.types.capacity_provider._deserialize_json(
                data["CapacityProvider"]
            )
        )
    else:
        raise DeserializationError(
            "GetCapacityProviderResponse.capacity_provider required"
        )
    return out
