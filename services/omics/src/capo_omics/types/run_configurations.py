"""Generated from Smithy shape ``com.amazonaws.omics#RunConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.vpc_config


class RunConfigurations(TypedDict, closed=True):
    vpc_config: NotRequired["capo_omics.types.vpc_config.VpcConfig"]
    """<p>VPC configuration for workflow runs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RunConfigurations) -> dict:
    out: dict = {}
    if "vpc_config" in value:
        import capo_omics.types.vpc_config

        out["vpcConfig"] = capo_omics.types.vpc_config._serialize_json(
            value["vpc_config"]
        )
    return out
