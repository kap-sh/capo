"""Generated from Smithy shape ``com.amazonaws.acm#AcmRenewalSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.acm_failure_reason
    import capo_acm.types.acm_renewal_status


class AcmRenewalSummary(TypedDict, closed=True):
    renewal_status: "capo_acm.types.acm_renewal_status.AcmRenewalStatus"
    """ACM RenewalStatus: where the renewal is."""
    renewal_status_reason: NotRequired[
        "capo_acm.types.acm_failure_reason.AcmFailureReason"
    ]
    """ACM RenewalStatusReason: why the renewal failed. Present only when ACM reports one."""
    updated_at: "datetime.datetime"
    """ACM UpdatedAt: when the renewal status last changed, as ACM reports it. This is the time ACM reports, not when the inventory read it."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmRenewalSummary) -> dict:
    out: dict = {}
    import capo_acm.types.acm_renewal_status

    out["RenewalStatus"] = capo_acm.types.acm_renewal_status.serialize_aws_json_1_1(
        value["renewal_status"]
    )
    if "renewal_status_reason" in value:
        import capo_acm.types.acm_failure_reason

        out["RenewalStatusReason"] = (
            capo_acm.types.acm_failure_reason.serialize_aws_json_1_1(
                value["renewal_status_reason"]
            )
        )
    import capo_acm.types._prelude.timestamp

    out["UpdatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["updated_at"]
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AcmRenewalSummary:
    out: AcmRenewalSummary = {}  # type: ignore[typeddict-item]
    if data.get("RenewalStatus") is not None:
        import capo_acm.types.acm_renewal_status

        out["renewal_status"] = (
            capo_acm.types.acm_renewal_status.deserialize_aws_json_1_1(
                data["RenewalStatus"]
            )
        )
    else:
        import typing

        out["renewal_status"] = typing.cast(
            "capo_acm.types.acm_renewal_status.AcmRenewalStatus", ""
        )
    if data.get("RenewalStatusReason") is not None:
        import capo_acm.types.acm_failure_reason

        out["renewal_status_reason"] = (
            capo_acm.types.acm_failure_reason.deserialize_aws_json_1_1(
                data["RenewalStatusReason"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
