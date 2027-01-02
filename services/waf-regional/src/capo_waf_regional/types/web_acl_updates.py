"""Generated from Smithy shape ``com.amazonaws.wafregional#WebACLUpdates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.web_acl_update

WebACLUpdates: TypeAlias = list["capo_waf_regional.types.web_acl_update.WebACLUpdate"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WebACLUpdates) -> list:
    import capo_waf_regional.types.web_acl_update

    out: list = []
    for item in value:
        out.append(capo_waf_regional.types.web_acl_update._serialize_aws_json_1_1(item))
    return out
