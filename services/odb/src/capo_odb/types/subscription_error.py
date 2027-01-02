"""Generated from Smithy shape ``com.amazonaws.odb#SubscriptionError``."""

from typing_extensions import NotRequired, TypedDict


class SubscriptionError(TypedDict, closed=True):
    error_message: NotRequired["str"]
    """<p>A human-readable message that describes the subscription error.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SubscriptionError:
    out: SubscriptionError = {}  # type: ignore[typeddict-item]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
