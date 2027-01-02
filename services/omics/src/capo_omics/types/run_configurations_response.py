"""Generated from Smithy shape ``com.amazonaws.omics#RunConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.vpc_config_response


class RunConfigurationsResponse(TypedDict, closed=True):
    vpc_config: NotRequired["capo_omics.types.vpc_config_response.VpcConfigResponse"]
    """<p>VPC configuration for workflow runs with computed VPC ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RunConfigurationsResponse:
    out: RunConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("vpcConfig") is not None:
        import capo_omics.types.vpc_config_response

        out["vpc_config"] = capo_omics.types.vpc_config_response._deserialize_json(
            data["vpcConfig"]
        )
    return out
