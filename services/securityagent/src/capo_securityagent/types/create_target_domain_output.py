"""Generated from Smithy shape ``com.amazonaws.securityagent#CreateTargetDomainOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_securityagent.types.target_domain_id
    import capo_securityagent.types.target_domain_status
    import capo_securityagent.types.verification_details


class CreateTargetDomainOutput(TypedDict, closed=True):
    target_domain_id: "capo_securityagent.types.target_domain_id.TargetDomainId"
    """<p>The unique identifier of the created target domain.</p>"""
    domain_name: "str"
    """<p>The domain name of the target domain.</p>"""
    verification_status: (
        "capo_securityagent.types.target_domain_status.TargetDomainStatus"
    )
    """<p>The current verification status of the target domain.</p>"""
    verification_status_reason: NotRequired["str"]
    """<p>The reason for the current target domain verification status.</p>"""
    verification_details: NotRequired[
        "capo_securityagent.types.verification_details.VerificationDetails"
    ]
    """<p>The verification details for the target domain, including the verification token and instructions.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time the target domain was created, in UTC format.</p>"""
    verified_at: NotRequired["datetime.datetime"]
    """<p>The date and time the target domain was verified, in UTC format.</p>"""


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
        import capo_securityagent.types.target_domain_status

        out["verification_status"] = (
            capo_securityagent.types.target_domain_status._deserialize_json(
                data["verificationStatus"]
            )
        )
    else:
        import typing

        out["verification_status"] = typing.cast(
            "capo_securityagent.types.target_domain_status.TargetDomainStatus", ""
        )
    if data.get("verificationStatusReason") is not None:
        out["verification_status_reason"] = data["verificationStatusReason"]
    if data.get("verificationDetails") is not None:
        import capo_securityagent.types.verification_details

        out["verification_details"] = (
            capo_securityagent.types.verification_details._deserialize_json(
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
