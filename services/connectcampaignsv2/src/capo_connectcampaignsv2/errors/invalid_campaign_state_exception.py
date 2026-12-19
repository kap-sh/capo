"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#InvalidCampaignStateException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import NotRequired, TypedDict

from capo_connectcampaignsv2.errors import ServiceError

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.campaign_state
    import capo_connectcampaignsv2.types.x_amazon_error_type


class InvalidCampaignStateException_(TypedDict, closed=True):
    state: "capo_connectcampaignsv2.types.campaign_state.CampaignState"
    message: "str"
    x_amz_error_type: NotRequired[
        "capo_connectcampaignsv2.types.x_amazon_error_type.XAmazonErrorType"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: InvalidCampaignStateException_) -> dict:
    out: dict = {}
    out["state"] = value["state"]
    out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> InvalidCampaignStateException_:
    out: InvalidCampaignStateException_ = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        out["state"] = data["state"]
    else:
        out["state"] = ""
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out


class InvalidCampaignStateException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.connectcampaignsv2#InvalidCampaignStateException``."""

    code: str | None = "InvalidCampaignStateException"

    def __init__(
        self,
        data: InvalidCampaignStateException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidCampaignStateException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_json(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidCampaignStateException":
        out = deserialize_json(data)
        if "x-amzn-ErrorType" in response.headers:
            out["x_amz_error_type"] = response.headers["x-amzn-ErrorType"]
        return cls(out, message, response=response)
