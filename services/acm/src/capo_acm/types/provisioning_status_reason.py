"""Generated from Smithy shape ``com.amazonaws.acm#ProvisioningStatusReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.provisioning_status_reason_code


class ProvisioningStatusReason(TypedDict, closed=True):
    code: "capo_acm.types.provisioning_status_reason_code.ProvisioningStatusReasonCode"
    """The cause, as a code."""
    message: NotRequired["str"]
    """The cause and what to do about it, for a person to read."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ProvisioningStatusReason) -> dict:
    out: dict = {}
    import capo_acm.types.provisioning_status_reason_code

    out["Code"] = capo_acm.types.provisioning_status_reason_code.serialize_aws_json_1_1(
        value["code"]
    )
    if "message" in value:
        out["Message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ProvisioningStatusReason:
    out: ProvisioningStatusReason = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_acm.types.provisioning_status_reason_code

        out["code"] = (
            capo_acm.types.provisioning_status_reason_code.deserialize_aws_json_1_1(
                data["Code"]
            )
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_acm.types.provisioning_status_reason_code.ProvisioningStatusReasonCode",
            "",
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
