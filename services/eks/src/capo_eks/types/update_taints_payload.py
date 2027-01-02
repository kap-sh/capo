"""Generated from Smithy shape ``com.amazonaws.eks#UpdateTaintsPayload``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.taints_list


class UpdateTaintsPayload(TypedDict, closed=True):
    add_or_update_taints: NotRequired["capo_eks.types.taints_list.taintsList"]
    """<p>Kubernetes taints to be added or updated.</p>"""
    remove_taints: NotRequired["capo_eks.types.taints_list.taintsList"]
    """<p>Kubernetes taints to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateTaintsPayload) -> dict:
    out: dict = {}
    if "add_or_update_taints" in value:
        import capo_eks.types.taints_list

        out["addOrUpdateTaints"] = capo_eks.types.taints_list._serialize_json(
            value["add_or_update_taints"]
        )
    if "remove_taints" in value:
        import capo_eks.types.taints_list

        out["removeTaints"] = capo_eks.types.taints_list._serialize_json(
            value["remove_taints"]
        )
    return out
