"""Generated from Smithy shape ``com.amazonaws.iam#ReportGenerationLimitExceededException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import ServiceError

if TYPE_CHECKING:
    import capo_iam.types.report_generation_limit_exceeded_message


class ReportGenerationLimitExceededException_(TypedDict, closed=True):
    message: NotRequired[
        "capo_iam.types.report_generation_limit_exceeded_message.reportGenerationLimitExceededMessage"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ReportGenerationLimitExceededException_:
    out: ReportGenerationLimitExceededException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    return out


class ReportGenerationLimitExceededException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.iam#ReportGenerationLimitExceededException``."""

    code: str | None = "ReportGenerationLimitExceededException"

    def __init__(
        self,
        data: ReportGenerationLimitExceededException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="ReportGenerationLimitExceededException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "ReportGenerationLimitExceededException":
        return cls(_deserialize_query(el), message, response=response)
