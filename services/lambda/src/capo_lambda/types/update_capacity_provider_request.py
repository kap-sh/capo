"""Generated from Smithy shape ``com.amazonaws.lambda#UpdateCapacityProviderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.capacity_provider_name
    import capo_lambda.types.capacity_provider_scaling_config
    import capo_lambda.types.capacity_provider_telemetry_config
    import capo_lambda.types.propagate_tags


class UpdateCapacityProviderRequest(TypedDict, closed=True):
    capacity_provider_name: (
        "capo_lambda.types.capacity_provider_name.CapacityProviderName"
    )
    """<p>The name of the capacity provider to update.</p>"""
    capacity_provider_scaling_config: NotRequired[
        "capo_lambda.types.capacity_provider_scaling_config.CapacityProviderScalingConfig"
    ]
    """<p>The updated scaling configuration for the capacity provider.</p>"""
    propagate_tags: NotRequired["capo_lambda.types.propagate_tags.PropagateTags"]
    telemetry_config: NotRequired[
        "capo_lambda.types.capacity_provider_telemetry_config.CapacityProviderTelemetryConfig"
    ]
    """<p>The updated telemetry configuration for the capacity provider.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCapacityProviderRequest) -> dict:
    out: dict = {}
    if "capacity_provider_scaling_config" in value:
        import capo_lambda.types.capacity_provider_scaling_config

        out["CapacityProviderScalingConfig"] = (
            capo_lambda.types.capacity_provider_scaling_config._serialize_json(
                value["capacity_provider_scaling_config"]
            )
        )
    if "propagate_tags" in value:
        import capo_lambda.types.propagate_tags

        out["PropagateTags"] = capo_lambda.types.propagate_tags._serialize_json(
            value["propagate_tags"]
        )
    if "telemetry_config" in value:
        import capo_lambda.types.capacity_provider_telemetry_config

        out["TelemetryConfig"] = (
            capo_lambda.types.capacity_provider_telemetry_config._serialize_json(
                value["telemetry_config"]
            )
        )
    return out
