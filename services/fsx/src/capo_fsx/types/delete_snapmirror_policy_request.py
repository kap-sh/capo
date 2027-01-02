"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteSnapmirrorPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.snapmirror_policy_id


class DeleteSnapmirrorPolicyRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    snapmirror_policy_id: NotRequired[
        "capo_fsx.types.snapmirror_policy_id.SnapmirrorPolicyId"
    ]
    """<p>The ID of the SnapMirror policy that you are deleting.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSnapmirrorPolicyRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "snapmirror_policy_id" in value:
        out["SnapmirrorPolicyId"] = value["snapmirror_policy_id"]
    return out
