"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateProfileShareInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.client_request_token
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.shared_with


class CreateProfileShareInput(TypedDict, closed=True):
    profile_arn: "capo_wellarchitected.types.profile_arn.ProfileArn"
    """<p>The profile ARN.</p>"""
    shared_with: NotRequired["capo_wellarchitected.types.shared_with.SharedWith"]
    client_request_token: NotRequired[
        "capo_wellarchitected.types.client_request_token.ClientRequestToken"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateProfileShareInput) -> dict:
    out: dict = {}
    if "shared_with" in value:
        out["SharedWith"] = value["shared_with"]
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    return out
