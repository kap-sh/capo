"""Generated from Smithy shape ``com.amazonaws.eks#UpdateLabelsPayload``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.labels_key_list
    import capo_eks.types.labels_map


class UpdateLabelsPayload(TypedDict, closed=True):
    add_or_update_labels: NotRequired["capo_eks.types.labels_map.labelsMap"]
    """<p>The Kubernetes <code>labels</code> to add or update.</p>"""
    remove_labels: NotRequired["capo_eks.types.labels_key_list.labelsKeyList"]
    """<p>The Kubernetes <code>labels</code> to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateLabelsPayload) -> dict:
    out: dict = {}
    if "add_or_update_labels" in value:
        import capo_eks.types.labels_map

        out["addOrUpdateLabels"] = capo_eks.types.labels_map._serialize_json(
            value["add_or_update_labels"]
        )
    if "remove_labels" in value:
        import capo_eks.types.labels_key_list

        out["removeLabels"] = capo_eks.types.labels_key_list._serialize_json(
            value["remove_labels"]
        )
    return out
