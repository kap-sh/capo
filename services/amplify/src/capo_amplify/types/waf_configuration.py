"""Generated from Smithy shape ``com.amazonaws.amplify#WafConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.status_reason
    import capo_amplify.types.waf_status
    import capo_amplify.types.web_acl_arn


class WafConfiguration(TypedDict, closed=True):
    web_acl_arn: NotRequired["capo_amplify.types.web_acl_arn.WebAclArn"]
    """<p>The Amazon Resource Name (ARN) for the web ACL associated with an Amplify app.</p>"""
    waf_status: NotRequired["capo_amplify.types.waf_status.WafStatus"]
    """<p>The status of the process to associate or disassociate a web ACL to an Amplify app.</p>"""
    status_reason: NotRequired["capo_amplify.types.status_reason.StatusReason"]
    """<p>The reason for the current status of the Firewall configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WafConfiguration:
    out: WafConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("webAclArn") is not None:
        out["web_acl_arn"] = data["webAclArn"]
    if data.get("wafStatus") is not None:
        import capo_amplify.types.waf_status

        out["waf_status"] = capo_amplify.types.waf_status._deserialize_json(
            data["wafStatus"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
