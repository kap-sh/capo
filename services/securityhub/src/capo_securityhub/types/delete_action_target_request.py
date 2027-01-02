"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteActionTargetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class DeleteActionTargetRequest(TypedDict, closed=True):
    action_target_arn: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Resource Name (ARN) of the custom action target to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteActionTargetRequest) -> dict:
    out: dict = {}
    return out
