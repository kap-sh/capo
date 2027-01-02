"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRoute53HostedZoneConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsRoute53HostedZoneConfigDetails(TypedDict, closed=True):
    comment: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> Any comments that you include about the hosted zone. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRoute53HostedZoneConfigDetails) -> dict:
    out: dict = {}
    if "comment" in value:
        out["Comment"] = value["comment"]
    return out


def _deserialize_json(data: dict) -> AwsRoute53HostedZoneConfigDetails:
    out: AwsRoute53HostedZoneConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("Comment") is not None:
        out["comment"] = data["Comment"]
    return out
