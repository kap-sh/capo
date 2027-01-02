"""Generated from Smithy shape ``com.amazonaws.datazone#SubscribedIamPrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.iam_principal_arn


class SubscribedIamPrincipal(TypedDict, closed=True):
    principal_arn: NotRequired["capo_datazone.types.iam_principal_arn.IamPrincipalArn"]
    """<p>The ARN of the subscribed IAM principal.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubscribedIamPrincipal:
    out: SubscribedIamPrincipal = {}  # type: ignore[typeddict-item]
    if data.get("principalArn") is not None:
        out["principal_arn"] = data["principalArn"]
    return out
