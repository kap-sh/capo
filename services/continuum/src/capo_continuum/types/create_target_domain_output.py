"""Generated from Smithy shape ``com.amazonaws.continuum#CreateTargetDomainOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.target_domain_id
    import capo_continuum.types.target_domain_status
    import capo_continuum.types.target_domain_verification_details


class CreateTargetDomainOutput(TypedDict, closed=True):
    target_domain_id: "capo_continuum.types.target_domain_id.TargetDomainId"
    """<p>Unique identifier of the created target domain.</p>"""
    domain_name: "str"
    """<p>Name of the created target domain.</p>"""
    verification_status: "capo_continuum.types.target_domain_status.TargetDomainStatus"
    """<p>Current verification status of the registered target domain.</p>"""
    verification_status_reason: NotRequired["str"]
    """<p>Reason for the current target domain verification status.</p>"""
    verification_details: NotRequired[
        "capo_continuum.types.target_domain_verification_details.TargetDomainVerificationDetails"
    ]
    """<p>Verification details to verify registered target domain.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>Timestamp when the target domain was registered.</p>"""
    verified_at: NotRequired["datetime.datetime"]
    """<p>Timestamp when the target domain was last successfully verified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTargetDomainOutput:
    out: CreateTargetDomainOutput = {}  # type: ignore[typeddict-item]
    if data.get("targetDomainId") is not None:
        out["target_domain_id"] = data["targetDomainId"]
    else:
        out["target_domain_id"] = ""
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    else:
        out["domain_name"] = ""
    if data.get("verificationStatus") is not None:
        import capo_continuum.types.target_domain_status

        out["verification_status"] = (
            capo_continuum.types.target_domain_status._deserialize_json(
                data["verificationStatus"]
            )
        )
    else:
        import typing

        out["verification_status"] = typing.cast(
            "capo_continuum.types.target_domain_status.TargetDomainStatus", ""
        )
    if data.get("verificationStatusReason") is not None:
        out["verification_status_reason"] = data["verificationStatusReason"]
    if data.get("verificationDetails") is not None:
        import capo_continuum.types.target_domain_verification_details

        out["verification_details"] = (
            capo_continuum.types.target_domain_verification_details._deserialize_json(
                data["verificationDetails"]
            )
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("verifiedAt") is not None:
        import datetime

        out["verified_at"] = datetime.datetime.fromisoformat(
            data["verifiedAt"].replace("Z", "+00:00")
        )
    return out
