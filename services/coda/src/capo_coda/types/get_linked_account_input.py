"""Generated from Smithy shape ``com.amazonaws.coda#GetLinkedAccountInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.linked_account_arn


class GetLinkedAccountInput(TypedDict, closed=True):
    linked_account_arn: "capo_coda.types.linked_account_arn.LinkedAccountArn"
    """<p>The ARN of the linked account to return.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetLinkedAccountInput) -> dict:
    out: dict = {}
    out["LinkedAccountArn"] = value["linked_account_arn"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetLinkedAccountInput:
    out: GetLinkedAccountInput = {}  # type: ignore[typeddict-item]
    if data.get("LinkedAccountArn") is not None:
        out["linked_account_arn"] = data["LinkedAccountArn"]
    else:
        out["linked_account_arn"] = ""
    return out
