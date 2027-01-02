"""Generated from Smithy shape ``com.amazonaws.iam#PolicyEvaluationException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.policy_evaluation_error_message


class PolicyEvaluationException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_iam.types.policy_evaluation_error_message.policyEvaluationErrorMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> PolicyEvaluationException_:
    out: PolicyEvaluationException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class PolicyEvaluationException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#PolicyEvaluationException``."""

    code: str | None = "PolicyEvaluationException"

    def __init__(
        self,
        data: PolicyEvaluationException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "server",
            is_throttling_error=False,
            is_retryable=False,
            code="PolicyEvaluationException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "PolicyEvaluationException":
        return cls(_deserialize_query(el), message, response=response)
