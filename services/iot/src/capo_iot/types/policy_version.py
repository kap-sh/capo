"""Generated from Smithy shape ``com.amazonaws.iot#PolicyVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.date_type
    import capo_iot.types.is_default_version
    import capo_iot.types.policy_version_id


class PolicyVersion(TypedDict, closed=True):
    version_id: NotRequired["capo_iot.types.policy_version_id.PolicyVersionId"]
    """<p>The policy version ID.</p>"""
    is_default_version: "capo_iot.types.is_default_version.IsDefaultVersion"
    """<p>Specifies whether the policy version is the default.</p>"""
    create_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The date and time the policy was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyVersion:
    out: PolicyVersion = {}  # type: ignore[typeddict-item]
    if data.get("versionId") is not None:
        out["version_id"] = data["versionId"]
    if data.get("isDefaultVersion") is not None:
        out["is_default_version"] = data["isDefaultVersion"]
    else:
        out["is_default_version"] = False
    if data.get("createDate") is not None:
        import capo_iot.types.date_type

        out["create_date"] = capo_iot.types.date_type._deserialize_json(
            data["createDate"]
        )
    return out
