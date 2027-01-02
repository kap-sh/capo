"""Generated from Smithy shape ``com.amazonaws.imagebuilder#DeleteDistributionConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.distribution_configuration_arn


class DeleteDistributionConfigurationRequest(TypedDict, closed=True):
    distribution_configuration_arn: "capo_imagebuilder.types.distribution_configuration_arn.DistributionConfigurationArn"
    """<p>The Amazon Resource Name (ARN) of the distribution configuration to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDistributionConfigurationRequest) -> dict:
    out: dict = {}
    return out
