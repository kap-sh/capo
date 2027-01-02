"""Generated from Smithy shape ``com.amazonaws.securityhub#UpdateActionTargetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class UpdateActionTargetRequest(TypedDict, closed=True):
    action_target_arn: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The ARN of the custom action target to update.</p>"""
    name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The updated name of the custom action target.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The updated description for the custom action target.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateActionTargetRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    return out
