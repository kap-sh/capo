"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#UpdateAppInstanceBotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.chime_arn


class UpdateAppInstanceBotResponse(TypedDict, closed=True):
    app_instance_bot_arn: NotRequired[
        "capo_chime_sdk_identity.types.chime_arn.ChimeArn"
    ]
    """<p>The ARN of the <code>AppInstanceBot</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAppInstanceBotResponse:
    out: UpdateAppInstanceBotResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppInstanceBotArn") is not None:
        out["app_instance_bot_arn"] = data["AppInstanceBotArn"]
    return out
