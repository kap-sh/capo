"""Generated from Smithy shape ``com.amazonaws.lambda#DeleteCapacityProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.capacity_provider_name


class DeleteCapacityProviderRequest(TypedDict, closed=True):
    capacity_provider_name: (
        "capo_lambda.types.capacity_provider_name.CapacityProviderName"
    )
    """<p>The name of the capacity provider to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteCapacityProviderRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteCapacityProviderRequest:
    out: DeleteCapacityProviderRequest = {}  # type: ignore[typeddict-item]
    if data.get("CapacityProviderName") is not None:
        out["capacity_provider_name"] = data["CapacityProviderName"]
    else:
        out["capacity_provider_name"] = ""
    return out
