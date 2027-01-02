"""Generated from Smithy shape ``com.amazonaws.iam#PolicyNotAttachableException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.policy_not_attachable_message


class PolicyNotAttachableException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_iam.types.policy_not_attachable_message.policyNotAttachableMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PolicyNotAttachableException_:
    out: PolicyNotAttachableException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class PolicyNotAttachableException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#PolicyNotAttachableException``."""

    code: str | None = "PolicyNotAttachableException"

    def __init__(
        self,
        data: PolicyNotAttachableException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="PolicyNotAttachableException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "PolicyNotAttachableException":
        return cls(_deserialize_query(el), message, response=response)
