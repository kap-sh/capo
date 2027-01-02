"""Generated from Smithy shape ``com.amazonaws.auditmanager#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.audit_manager_arn
    import capo_auditmanager.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_auditmanager.types.audit_manager_arn.AuditManagerArn"
    """<p> The Amazon Resource Name (ARN) of the resource. </p>"""
    tags: "capo_auditmanager.types.tag_map.TagMap"
    """<p> The tags that are associated with the resource. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_auditmanager.types.tag_map

    out["tags"] = capo_auditmanager.types.tag_map._serialize_json(value["tags"])
    return out
