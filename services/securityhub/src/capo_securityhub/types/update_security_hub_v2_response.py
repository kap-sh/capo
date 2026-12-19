"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateSecurityHubV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class UpdateSecurityHubV2Response(TypedDict, closed=True):
    hub_v2_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the service resource.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateSecurityHubV2Response) -> dict:
    out: dict = {}
    if "hub_v2_arn" in value:
        out["HubV2Arn"] = value["hub_v2_arn"]
    return out


def deserialize_json(data: dict) -> UpdateSecurityHubV2Response:
    out: UpdateSecurityHubV2Response = {}  # type: ignore[typeddict-item]
    if data.get("HubV2Arn") is not None:
        out["hub_v2_arn"] = data["HubV2Arn"]
    return out
