"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsAmazonMqBrokerUsersDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsAmazonMqBrokerUsersDetails(TypedDict, closed=True):
    pending_change: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The type of change pending for the broker user. </p>"""
    username: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The username of the broker user. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsAmazonMqBrokerUsersDetails) -> dict:
    out: dict = {}
    if "pending_change" in value:
        out["PendingChange"] = value["pending_change"]
    if "username" in value:
        out["Username"] = value["username"]
    return out


def _deserialize_json(data: dict) -> AwsAmazonMqBrokerUsersDetails:
    out: AwsAmazonMqBrokerUsersDetails = {}  # type: ignore[typeddict-item]
    if data.get("PendingChange") is not None:
        out["pending_change"] = data["PendingChange"]
    if data.get("Username") is not None:
        out["username"] = data["Username"]
    return out
