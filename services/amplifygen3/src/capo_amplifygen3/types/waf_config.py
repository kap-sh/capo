"""Generated from Smithy shape ``com.amazonaws.amplifygen3#WafConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.waf_status
    import capo_amplifygen3.types.waf_status_reason_code
    import capo_amplifygen3.types.web_acl_arn


class WafConfig(TypedDict, closed=True):
    web_acl_arn: NotRequired["capo_amplifygen3.types.web_acl_arn.WebAclArn"]
    """<p>The Amazon Resource Name (ARN) of the AWS WAF web ACL.</p>"""
    waf_status: NotRequired["capo_amplifygen3.types.waf_status.WafStatus"]
    """<p>The status of the AWS WAF web ACL association.</p>"""
    status_reason: NotRequired["str"]
    """<p>A human-readable explanation of the status. Present when WafStatus is ASSOCIATION_FAILED or DISASSOCIATION_FAILED.</p>"""
    status_reason_code: NotRequired[
        "capo_amplifygen3.types.waf_status_reason_code.WafStatusReasonCode"
    ]
    """<p>A code that identifies the reason for the status. Present when WafStatus is ASSOCIATION_FAILED or DISASSOCIATION_FAILED.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: WafConfig) -> dict:
    out: dict = {}
    if "web_acl_arn" in value:
        out["WebAclArn"] = value["web_acl_arn"]
    if "waf_status" in value:
        import capo_amplifygen3.types.waf_status

        out["WafStatus"] = capo_amplifygen3.types.waf_status.serialize_json(
            value["waf_status"]
        )
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    if "status_reason_code" in value:
        import capo_amplifygen3.types.waf_status_reason_code

        out["StatusReasonCode"] = (
            capo_amplifygen3.types.waf_status_reason_code.serialize_json(
                value["status_reason_code"]
            )
        )
    return out


def deserialize_json(data: dict) -> WafConfig:
    out: WafConfig = {}  # type: ignore[typeddict-item]
    if data.get("WebAclArn") is not None:
        out["web_acl_arn"] = data["WebAclArn"]
    if data.get("WafStatus") is not None:
        import capo_amplifygen3.types.waf_status

        out["waf_status"] = capo_amplifygen3.types.waf_status.deserialize_json(
            data["WafStatus"]
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("StatusReasonCode") is not None:
        import capo_amplifygen3.types.waf_status_reason_code

        out["status_reason_code"] = (
            capo_amplifygen3.types.waf_status_reason_code.deserialize_json(
                data["StatusReasonCode"]
            )
        )
    return out
