"""Generated from Smithy shape ``com.amazonaws.mgn#SegmentCreateOperation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.scope_tags_map
    import capo_mgn.types.segment_description
    import capo_mgn.types.segment_name


class SegmentCreateOperation(TypedDict, closed=True):
    name: "capo_mgn.types.segment_name.SegmentName"
    """<p>The name of the new segment.</p>"""
    description: NotRequired["capo_mgn.types.segment_description.SegmentDescription"]
    """<p>A description of the new segment.</p>"""
    target_account: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>The target AWS account for the new segment.</p>"""
    scope_tags: NotRequired["capo_mgn.types.scope_tags_map.ScopeTagsMap"]
    """<p>Scope tags for the new segment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentCreateOperation) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "target_account" in value:
        out["targetAccount"] = value["target_account"]
    if "scope_tags" in value:
        import capo_mgn.types.scope_tags_map

        out["scopeTags"] = capo_mgn.types.scope_tags_map._serialize_json(
            value["scope_tags"]
        )
    return out


def _redact_sensitive(value: SegmentCreateOperation) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "scope_tags" in value:
        out["scope_tags"] = "*** Sensitive Data Redacted ***"
    return out
