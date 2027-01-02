"""Generated from Smithy shape ``com.amazonaws.codecommit#MaximumRuleTemplatesAssociatedWithRepositoryException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_codecommit.errors import ServiceError

if TYPE_CHECKING:
    import capo_codecommit.types.message


class MaximumRuleTemplatesAssociatedWithRepositoryException_(TypedDict, closed=True):
    message: NotRequired["capo_codecommit.types.message.Message"]
    """<p>Any message associated with the exception.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> MaximumRuleTemplatesAssociatedWithRepositoryException_:
    out: MaximumRuleTemplatesAssociatedWithRepositoryException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class MaximumRuleTemplatesAssociatedWithRepositoryException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.codecommit#MaximumRuleTemplatesAssociatedWithRepositoryException``."""

    code: str | None = "MaximumRuleTemplatesAssociatedWithRepositoryException"

    def __init__(
        self,
        data: MaximumRuleTemplatesAssociatedWithRepositoryException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="MaximumRuleTemplatesAssociatedWithRepositoryException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "MaximumRuleTemplatesAssociatedWithRepositoryException":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
