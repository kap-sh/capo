"""Generated from Smithy shape ``com.amazonaws.ivs#GetFailoverSlateConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.failover_slate_configuration_arn


class GetFailoverSlateConfigurationRequest(TypedDict, closed=True):
    arn: "capo_ivs.types.failover_slate_configuration_arn.FailoverSlateConfigurationArn"
    """<p>ARN of the failover slate configuration to be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetFailoverSlateConfigurationRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
