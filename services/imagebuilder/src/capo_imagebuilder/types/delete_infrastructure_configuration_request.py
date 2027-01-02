"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteInfrastructureConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.infrastructure_configuration_arn


class DeleteInfrastructureConfigurationRequest(TypedDict, closed=True):
    infrastructure_configuration_arn: "capo_imagebuilder.types.infrastructure_configuration_arn.InfrastructureConfigurationArn"
    """<p>The Amazon Resource Name (ARN) of the infrastructure configuration to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteInfrastructureConfigurationRequest) -> dict:
    out: dict = {}
    return out
