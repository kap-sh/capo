"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsClusterDefaultCapacityProviderStrategyDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsEcsClusterDefaultCapacityProviderStrategyDetails(TypedDict, closed=True):
    base: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The minimum number of tasks to run on the specified capacity provider.</p>"""
    capacity_provider: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the capacity provider.</p>"""
    weight: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The relative percentage of the total number of tasks launched that should use the capacity provider.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsClusterDefaultCapacityProviderStrategyDetails) -> dict:
    out: dict = {}
    if "base" in value:
        out["Base"] = value["base"]
    if "capacity_provider" in value:
        out["CapacityProvider"] = value["capacity_provider"]
    if "weight" in value:
        out["Weight"] = value["weight"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEcsClusterDefaultCapacityProviderStrategyDetails:
    out: AwsEcsClusterDefaultCapacityProviderStrategyDetails = {}  # type: ignore[typeddict-item]
    if data.get("Base") is not None:
        out["base"] = data["Base"]
    if data.get("CapacityProvider") is not None:
        out["capacity_provider"] = data["CapacityProvider"]
    if data.get("Weight") is not None:
        out["weight"] = data["Weight"]
    return out
