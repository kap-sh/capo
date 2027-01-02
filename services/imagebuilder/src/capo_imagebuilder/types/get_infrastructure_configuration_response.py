"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetInfrastructureConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.infrastructure_configuration
    import capo_imagebuilder.types.non_empty_string


class GetInfrastructureConfigurationResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    infrastructure_configuration: NotRequired[
        "capo_imagebuilder.types.infrastructure_configuration.InfrastructureConfiguration"
    ]
    """<p>The infrastructure configuration object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInfrastructureConfigurationResponse:
    out: GetInfrastructureConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("infrastructureConfiguration") is not None:
        import capo_imagebuilder.types.infrastructure_configuration

        out["infrastructure_configuration"] = (
            capo_imagebuilder.types.infrastructure_configuration._deserialize_json(
                data["infrastructureConfiguration"]
            )
        )
    return out
