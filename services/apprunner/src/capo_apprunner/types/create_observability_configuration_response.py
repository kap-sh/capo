"""Generated from Smithy shape ``com.amazonaws.apprunner#CreateObservabilityConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_apprunner.errors import DeserializationError

if TYPE_CHECKING:
    import capo_apprunner.types.observability_configuration


class CreateObservabilityConfigurationResponse(TypedDict, closed=True):
    observability_configuration: (
        "capo_apprunner.types.observability_configuration.ObservabilityConfiguration"
    )
    """<p>A description of the App Runner observability configuration that's created by this request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateObservabilityConfigurationResponse:
    out: CreateObservabilityConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ObservabilityConfiguration") is not None:
        import capo_apprunner.types.observability_configuration

        out["observability_configuration"] = (
            capo_apprunner.types.observability_configuration._deserialize_aws_json_1_0(
                data["ObservabilityConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "CreateObservabilityConfigurationResponse.observability_configuration required"
        )
    return out
