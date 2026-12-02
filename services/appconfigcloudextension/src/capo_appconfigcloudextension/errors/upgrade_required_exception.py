"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#UpgradeRequiredException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_appconfigcloudextension.errors import ServiceError

if TYPE_CHECKING:
    import capo_appconfigcloudextension.types.upgrade_required_reason


class UpgradeRequiredException_(TypedDict, closed=True):
    message: "str"
    """A description of the error."""
    reason: "capo_appconfigcloudextension.types.upgrade_required_reason.UpgradeRequiredReason"
    """What needs the newer version."""
    extension: "str"
    """The Extension the request is for."""
    version: "str"
    """The Extension's version."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpgradeRequiredException_) -> dict:
    out: dict = {}
    out["message"] = value["message"]
    import capo_appconfigcloudextension.types.upgrade_required_reason

    out["reason"] = (
        capo_appconfigcloudextension.types.upgrade_required_reason.serialize_aws_json_1_1(
            value["reason"]
        )
    )
    out["extension"] = value["extension"]
    out["version"] = value["version"]
    return out


def deserialize_aws_json_1_1(data: dict) -> UpgradeRequiredException_:
    out: UpgradeRequiredException_ = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    if data.get("reason") is not None:
        import capo_appconfigcloudextension.types.upgrade_required_reason

        out["reason"] = (
            capo_appconfigcloudextension.types.upgrade_required_reason.deserialize_aws_json_1_1(
                data["reason"]
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_appconfigcloudextension.types.upgrade_required_reason.UpgradeRequiredReason",
            "",
        )
    if data.get("extension") is not None:
        out["extension"] = data["extension"]
    else:
        out["extension"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    return out


class UpgradeRequiredException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.appconfigcloudextension#UpgradeRequiredException``."""

    code: str | None = "UpgradeRequiredException"

    def __init__(
        self,
        data: UpgradeRequiredException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="UpgradeRequiredException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_aws_json_1_1(
        cls, data: dict, message: str | None = None, *, response: zapros.Response
    ) -> "UpgradeRequiredException":
        return cls(deserialize_aws_json_1_1(data), message, response=response)
