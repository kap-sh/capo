"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetDistributionConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.distribution_configuration
    import capo_imagebuilder.types.non_empty_string


class GetDistributionConfigurationResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    distribution_configuration: NotRequired[
        "capo_imagebuilder.types.distribution_configuration.DistributionConfiguration"
    ]
    """<p>The distribution configuration object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDistributionConfigurationResponse:
    out: GetDistributionConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("distributionConfiguration") is not None:
        import capo_imagebuilder.types.distribution_configuration

        out["distribution_configuration"] = (
            capo_imagebuilder.types.distribution_configuration._deserialize_json(
                data["distributionConfiguration"]
            )
        )
    return out
