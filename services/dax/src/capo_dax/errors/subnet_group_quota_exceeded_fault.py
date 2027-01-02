"""Generated from Smithy shape ``com.amazonaws.dax#SubnetGroupQuotaExceededFault``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_dax.errors import ServiceError

if TYPE_CHECKING:
    import capo_dax.types.exception_message


class SubnetGroupQuotaExceededFault_(TypedDict, closed=True):
    message: NotRequired["capo_dax.types.exception_message.ExceptionMessage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SubnetGroupQuotaExceededFault_:
    out: SubnetGroupQuotaExceededFault_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class SubnetGroupQuotaExceededFault(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.dax#SubnetGroupQuotaExceededFault``."""

    code: str | None = "SubnetGroupQuotaExceededFault"

    def __init__(
        self,
        data: SubnetGroupQuotaExceededFault_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="SubnetGroupQuotaExceededFault",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "SubnetGroupQuotaExceededFault":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)
