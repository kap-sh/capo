"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteInfrastructureConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.infrastructure_configuration_arn


class DeleteInfrastructureConfigurationRequest(TypedDict, closed=True):
    infrastructure_configuration_arn: "capo_imagebuilder.types.infrastructure_configuration_arn.InfrastructureConfigurationArn"
    """<p>The Amazon Resource Name (ARN) of the infrastructure configuration to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteInfrastructureConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteInfrastructureConfigurationRequest:
    out: DeleteInfrastructureConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("infrastructureConfigurationArn") is not None:
        out["infrastructure_configuration_arn"] = data["infrastructureConfigurationArn"]
    else:
        out["infrastructure_configuration_arn"] = ""
    return out
