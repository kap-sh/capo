"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElbLoadBalancerAdditionalAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsElbLoadBalancerAdditionalAttribute(TypedDict, closed=True):
    key: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the attribute.</p>"""
    value: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The value of the attribute.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElbLoadBalancerAdditionalAttribute) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> AwsElbLoadBalancerAdditionalAttribute:
    out: AwsElbLoadBalancerAdditionalAttribute = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
