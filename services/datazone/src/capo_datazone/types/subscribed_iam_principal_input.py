"""Generated from Smithy shape ``com.amazonaws.datazone#SubscribedIamPrincipalInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.iam_principal_arn


class SubscribedIamPrincipalInput(TypedDict, closed=True):
    identifier: NotRequired["capo_datazone.types.iam_principal_arn.IamPrincipalArn"]
    """<p>The ARN of the subscribed IAM principal.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubscribedIamPrincipalInput) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["identifier"] = value["identifier"]
    return out
