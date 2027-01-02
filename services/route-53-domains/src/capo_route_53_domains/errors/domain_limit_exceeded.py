"""Generated from Smithy shape ``com.amazonaws.route53domains#DomainLimitExceeded``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_route_53_domains.errors import ServiceError

if TYPE_CHECKING:
    import capo_route_53_domains.types.error_message


class DomainLimitExceeded_(TypedDict, closed=True):
    message: NotRequired["capo_route_53_domains.types.error_message.ErrorMessage"]
    """<p>The number of domains has exceeded the allowed threshold for the account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DomainLimitExceeded_:
    out: DomainLimitExceeded_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DomainLimitExceeded_:
    out: DomainLimitExceeded_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


class DomainLimitExceeded(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.route53domains#DomainLimitExceeded``."""

    code: str | None = "DomainLimitExceeded"

    def __init__(
        self,
        data: DomainLimitExceeded_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="DomainLimitExceeded",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def _from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DomainLimitExceeded":
        return cls(_deserialize_aws_json_1_1(data), message, response=response)

    @classmethod
    def _from_cbor(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "DomainLimitExceeded":
        return cls(_deserialize_cbor(data), message, response=response)
