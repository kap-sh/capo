"""Generated from Smithy shape ``com.amazonaws.coda#GetLinkedAccountInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.linked_account_arn


class GetLinkedAccountInput(TypedDict, closed=True):
    linked_account_arn: "capo_coda.types.linked_account_arn.LinkedAccountArn"
    """<p>The ARN of the linked account to return.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetLinkedAccountInput) -> dict:
    out: dict = {}
    out["LinkedAccountArn"] = value["linked_account_arn"]
    return out
