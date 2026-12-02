"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseWriteResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_id
    import capo_cloudwatchomni.types.case_status
    import capo_cloudwatchomni.types.case_status_reason


class CaseWriteResult(TypedDict, closed=True):
    case_id: "capo_cloudwatchomni.types.case_id.CaseId"
    """The ID of the case that was written."""
    status: "capo_cloudwatchomni.types.case_status.CaseStatus"
    """The status of the case, derived from its scores and the run's rule, if the run has one."""
    status_reason: NotRequired[
        "capo_cloudwatchomni.types.case_status_reason.CaseStatusReason"
    ]
    """The reason for the status. Present only for statuses that have a reason."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseWriteResult) -> dict:
    out: dict = {}
    out["caseId"] = value["case_id"]
    import capo_cloudwatchomni.types.case_status

    out["status"] = capo_cloudwatchomni.types.case_status.serialize_cbor(
        value["status"]
    )
    if "status_reason" in value:
        import capo_cloudwatchomni.types.case_status_reason

        out["statusReason"] = (
            capo_cloudwatchomni.types.case_status_reason.serialize_cbor(
                value["status_reason"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> CaseWriteResult:
    out: CaseWriteResult = {}  # type: ignore[typeddict-item]
    if data.get("caseId") is not None:
        out["case_id"] = data["caseId"]
    else:
        out["case_id"] = ""
    if data.get("status") is not None:
        import capo_cloudwatchomni.types.case_status

        out["status"] = capo_cloudwatchomni.types.case_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_cloudwatchomni.types.case_status.CaseStatus", ""
        )
    if data.get("statusReason") is not None:
        import capo_cloudwatchomni.types.case_status_reason

        out["status_reason"] = (
            capo_cloudwatchomni.types.case_status_reason.deserialize_cbor(
                data["statusReason"]
            )
        )
    return out
