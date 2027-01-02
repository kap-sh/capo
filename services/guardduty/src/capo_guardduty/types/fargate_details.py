"""Generated from Smithy shape ``com.amazonaws.guardduty#FargateDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.issues
    import capo_guardduty.types.management_type


class FargateDetails(TypedDict, closed=True):
    issues: NotRequired["capo_guardduty.types.issues.Issues"]
    """<p>Runtime coverage issues identified for the resource running on Amazon Web Services Fargate.</p>"""
    management_type: NotRequired["capo_guardduty.types.management_type.ManagementType"]
    """<p>Indicates how the GuardDuty security agent is managed for this resource.</p> <ul> <li> <p> <code>AUTO_MANAGED</code> indicates that GuardDuty deploys and manages updates for this resource.</p> </li> <li> <p> <code>DISABLED</code> indicates that the deployment of the GuardDuty security agent is disabled for this resource.</p> </li> </ul> <note> <p>The <code>MANUAL</code> status doesn't apply to the Amazon Web Services Fargate (Amazon ECS only) woprkloads.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FargateDetails:
    out: FargateDetails = {}  # type: ignore[typeddict-item]
    if data.get("issues") is not None:
        import capo_guardduty.types.issues

        out["issues"] = capo_guardduty.types.issues._deserialize_json(data["issues"])
    if data.get("managementType") is not None:
        import capo_guardduty.types.management_type

        out["management_type"] = capo_guardduty.types.management_type._deserialize_json(
            data["managementType"]
        )
    return out
