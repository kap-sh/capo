"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#DeleteAppInstanceUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.chime_arn


class DeleteAppInstanceUserRequest(TypedDict, closed=True):
    app_instance_user_arn: "capo_chime_sdk_identity.types.chime_arn.ChimeArn"
    """<p>The ARN of the user request being deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAppInstanceUserRequest) -> dict:
    out: dict = {}
    return out
