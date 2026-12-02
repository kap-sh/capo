"""Generated from Smithy shape ``com.amazonaws.context#GetCurationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.curation_policy_id
    import capo_context.types.curation_policy_version


class GetCurationPolicyRequest(TypedDict, closed=True):
    curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId"
    """<p>The ID of the curation policy to return.</p>"""
    version: NotRequired[
        "capo_context.types.curation_policy_version.CurationPolicyVersion"
    ]
    """<p>The version to return: <code>DRAFT</code> for the working copy, or a published version number. If you omit it, AWS Context returns the working copy.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetCurationPolicyRequest) -> dict:
    out: dict = {}
    out["curationPolicyId"] = value["curation_policy_id"]
    if "version" in value:
        out["version"] = value["version"]
    return out


def deserialize_cbor(data: dict) -> GetCurationPolicyRequest:
    out: GetCurationPolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("curationPolicyId") is not None:
        out["curation_policy_id"] = data["curationPolicyId"]
    else:
        out["curation_policy_id"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
