"""Generated from Smithy shape ``com.amazonaws.lightsail#ResetDistributionCacheRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name


class ResetDistributionCacheRequest(TypedDict, closed=True):
    distribution_name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the distribution for which to reset cache.</p> <p>Use the <code>GetDistributions</code> action to get a list of distribution names that you can specify.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResetDistributionCacheRequest) -> dict:
    out: dict = {}
    if "distribution_name" in value:
        out["distributionName"] = value["distribution_name"]
    return out
