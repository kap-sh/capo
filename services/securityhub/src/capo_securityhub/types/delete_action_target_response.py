"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteActionTargetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class DeleteActionTargetResponse(TypedDict, closed=True):
    action_target_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the custom action target that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteActionTargetResponse:
    out: DeleteActionTargetResponse = {}  # type: ignore[typeddict-item]
    if data.get("ActionTargetArn") is not None:
        out["action_target_arn"] = data["ActionTargetArn"]
    return out
