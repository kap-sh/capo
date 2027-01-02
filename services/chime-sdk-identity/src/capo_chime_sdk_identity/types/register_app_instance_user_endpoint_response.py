"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#RegisterAppInstanceUserEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.chime_arn
    import capo_chime_sdk_identity.types.string64


class RegisterAppInstanceUserEndpointResponse(TypedDict, closed=True):
    app_instance_user_arn: NotRequired[
        "capo_chime_sdk_identity.types.chime_arn.ChimeArn"
    ]
    """<p>The ARN of the <code>AppInstanceUser</code>.</p>"""
    endpoint_id: NotRequired["capo_chime_sdk_identity.types.string64.String64"]
    """<p>The unique identifier of the <code>AppInstanceUserEndpoint</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterAppInstanceUserEndpointResponse:
    out: RegisterAppInstanceUserEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("AppInstanceUserArn") is not None:
        out["app_instance_user_arn"] = data["AppInstanceUserArn"]
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    return out
