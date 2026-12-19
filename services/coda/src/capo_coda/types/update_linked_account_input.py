"""Generated from Smithy shape ``com.amazonaws.coda#UpdateLinkedAccountInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.client_token
    import capo_coda.types.display_name
    import capo_coda.types.linked_account_arn


class UpdateLinkedAccountInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    linked_account_arn: "capo_coda.types.linked_account_arn.LinkedAccountArn"
    """<p>The ARN of the linked account to update.</p>"""
    display_name: NotRequired["capo_coda.types.display_name.DisplayName"]
    """<p>The new display name of the linked account. If you do not specify this parameter, the display name does not change. Specify an empty string to remove the display name.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UpdateLinkedAccountInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["LinkedAccountArn"] = value["linked_account_arn"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    return out


def deserialize_aws_json_1_0(data: dict) -> UpdateLinkedAccountInput:
    out: UpdateLinkedAccountInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("LinkedAccountArn") is not None:
        out["linked_account_arn"] = data["LinkedAccountArn"]
    else:
        out["linked_account_arn"] = ""
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    return out
