"""Generated from Smithy shape ``com.amazonaws.imagebuilder#CreateInfrastructureConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.client_token
    import capo_imagebuilder.types.infrastructure_configuration_arn
    import capo_imagebuilder.types.non_empty_string


class CreateInfrastructureConfigurationResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    client_token: NotRequired["capo_imagebuilder.types.client_token.ClientToken"]
    """<p>The client token that uniquely identifies the request.</p>"""
    infrastructure_configuration_arn: NotRequired[
        "capo_imagebuilder.types.infrastructure_configuration_arn.InfrastructureConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the infrastructure configuration that was created by this request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateInfrastructureConfigurationResponse:
    out: CreateInfrastructureConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("infrastructureConfigurationArn") is not None:
        out["infrastructure_configuration_arn"] = data["infrastructureConfigurationArn"]
    return out
