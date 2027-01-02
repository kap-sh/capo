"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsSnsTopicSubscription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsSnsTopicSubscription(TypedDict, closed=True):
    endpoint: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The subscription's endpoint (format depends on the protocol).</p>"""
    protocol: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The subscription's protocol.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsSnsTopicSubscription) -> dict:
    out: dict = {}
    if "endpoint" in value:
        out["Endpoint"] = value["endpoint"]
    if "protocol" in value:
        out["Protocol"] = value["protocol"]
    return out


def _deserialize_json(data: dict) -> AwsSnsTopicSubscription:
    out: AwsSnsTopicSubscription = {}  # type: ignore[typeddict-item]
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    if data.get("Protocol") is not None:
        out["protocol"] = data["Protocol"]
    return out
