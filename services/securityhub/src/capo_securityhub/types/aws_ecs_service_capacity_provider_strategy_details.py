"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsServiceCapacityProviderStrategyDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsEcsServiceCapacityProviderStrategyDetails(TypedDict, closed=True):
    base: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The minimum number of tasks to run on the capacity provider. Only one strategy item can specify a value for <code>Base</code>.</p> <p>The value must be between 0 and 100000.</p>"""
    capacity_provider: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The short name of the capacity provider.</p>"""
    weight: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The relative percentage of the total number of tasks that should use the capacity provider.</p> <p>If no weight is specified, the default value is 0. At least one capacity provider must have a weight greater than 0.</p> <p>The value can be between 0 and 1000.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsServiceCapacityProviderStrategyDetails) -> dict:
    out: dict = {}
    if "base" in value:
        out["Base"] = value["base"]
    if "capacity_provider" in value:
        out["CapacityProvider"] = value["capacity_provider"]
    if "weight" in value:
        out["Weight"] = value["weight"]
    return out


def _deserialize_json(data: dict) -> AwsEcsServiceCapacityProviderStrategyDetails:
    out: AwsEcsServiceCapacityProviderStrategyDetails = {}  # type: ignore[typeddict-item]
    if data.get("Base") is not None:
        out["base"] = data["Base"]
    if data.get("CapacityProvider") is not None:
        out["capacity_provider"] = data["CapacityProvider"]
    if data.get("Weight") is not None:
        out["weight"] = data["Weight"]
    return out
