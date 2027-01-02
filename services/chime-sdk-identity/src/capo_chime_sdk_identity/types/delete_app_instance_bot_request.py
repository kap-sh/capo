"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#DeleteAppInstanceBotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.chime_arn


class DeleteAppInstanceBotRequest(TypedDict, closed=True):
    app_instance_bot_arn: "capo_chime_sdk_identity.types.chime_arn.ChimeArn"
    """<p>The ARN of the <code>AppInstanceBot</code> being deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAppInstanceBotRequest) -> dict:
    out: dict = {}
    return out
