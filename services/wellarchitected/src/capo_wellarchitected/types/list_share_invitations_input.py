"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ListShareInvitationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_name_prefix
    import capo_wellarchitected.types.max_results
    import capo_wellarchitected.types.next_token
    import capo_wellarchitected.types.profile_name_prefix
    import capo_wellarchitected.types.share_resource_type
    import capo_wellarchitected.types.template_name_prefix
    import capo_wellarchitected.types.workload_name_prefix


class ListShareInvitationsInput(TypedDict, closed=True):
    workload_name_prefix: NotRequired[
        "capo_wellarchitected.types.workload_name_prefix.WorkloadNamePrefix"
    ]
    lens_name_prefix: NotRequired[
        "capo_wellarchitected.types.lens_name_prefix.LensNamePrefix"
    ]
    """<p>An optional string added to the beginning of each lens name returned in the results.</p>"""
    share_resource_type: NotRequired[
        "capo_wellarchitected.types.share_resource_type.ShareResourceType"
    ]
    """<p>The type of share invitations to be returned.</p>"""
    next_token: NotRequired["capo_wellarchitected.types.next_token.NextToken"]
    max_results: NotRequired["capo_wellarchitected.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for this request.</p>"""
    profile_name_prefix: NotRequired[
        "capo_wellarchitected.types.profile_name_prefix.ProfileNamePrefix"
    ]
    """<p>An optional string added to the beginning of each profile name returned in the results.</p>"""
    template_name_prefix: NotRequired[
        "capo_wellarchitected.types.template_name_prefix.TemplateNamePrefix"
    ]
    """<p>An optional string added to the beginning of each review template name returned in the results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListShareInvitationsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListShareInvitationsInput:
    out: ListShareInvitationsInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkloadNamePrefix") is not None:
        out["workload_name_prefix"] = data["WorkloadNamePrefix"]
    if data.get("LensNamePrefix") is not None:
        out["lens_name_prefix"] = data["LensNamePrefix"]
    if data.get("ShareResourceType") is not None:
        import capo_wellarchitected.types.share_resource_type

        out["share_resource_type"] = (
            capo_wellarchitected.types.share_resource_type.deserialize_json(
                data["ShareResourceType"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("ProfileNamePrefix") is not None:
        out["profile_name_prefix"] = data["ProfileNamePrefix"]
    if data.get("TemplateNamePrefix") is not None:
        out["template_name_prefix"] = data["TemplateNamePrefix"]
    return out
