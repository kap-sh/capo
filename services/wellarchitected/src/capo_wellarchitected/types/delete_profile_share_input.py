"""Generated from Smithy shape ``com.amazonaws.wellarchitected#DeleteProfileShareInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.client_request_token
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.share_id


class DeleteProfileShareInput(TypedDict, closed=True):
    share_id: "capo_wellarchitected.types.share_id.ShareId"
    profile_arn: "capo_wellarchitected.types.profile_arn.ProfileArn"
    """<p>The profile ARN.</p>"""
    client_request_token: NotRequired[
        "capo_wellarchitected.types.client_request_token.ClientRequestToken"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProfileShareInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProfileShareInput:
    out: DeleteProfileShareInput = {}  # type: ignore[typeddict-item]
    if data.get("ShareId") is not None:
        out["share_id"] = data["ShareId"]
    else:
        out["share_id"] = ""
    if data.get("ProfileArn") is not None:
        out["profile_arn"] = data["ProfileArn"]
    else:
        out["profile_arn"] = ""
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    return out
