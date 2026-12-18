"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteActionTargetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class DeleteActionTargetRequest(TypedDict, closed=True):
    action_target_arn: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Resource Name (ARN) of the custom action target to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteActionTargetRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteActionTargetRequest:
    out: DeleteActionTargetRequest = {}  # type: ignore[typeddict-item]
    if data.get("ActionTargetArn") is not None:
        out["action_target_arn"] = data["ActionTargetArn"]
    else:
        out["action_target_arn"] = ""
    return out
