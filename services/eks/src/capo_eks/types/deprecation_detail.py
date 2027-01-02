"""Generated from Smithy shape ``com.amazonaws.eks#DeprecationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.client_stats
    import capo_eks.types.string


class DeprecationDetail(TypedDict, closed=True):
    usage: NotRequired["capo_eks.types.string.String"]
    """<p>The deprecated version of the resource.</p>"""
    replaced_with: NotRequired["capo_eks.types.string.String"]
    """<p>The newer version of the resource to migrate to if applicable. </p>"""
    stop_serving_version: NotRequired["capo_eks.types.string.String"]
    """<p>The version of the software where the deprecated resource version will stop being served.</p>"""
    start_serving_replacement_version: NotRequired["capo_eks.types.string.String"]
    """<p>The version of the software where the newer resource version became available to migrate to if applicable.</p>"""
    client_stats: NotRequired["capo_eks.types.client_stats.ClientStats"]
    """<p>Details about Kubernetes clients using the deprecated resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeprecationDetail:
    out: DeprecationDetail = {}  # type: ignore[typeddict-item]
    if data.get("usage") is not None:
        out["usage"] = data["usage"]
    if data.get("replacedWith") is not None:
        out["replaced_with"] = data["replacedWith"]
    if data.get("stopServingVersion") is not None:
        out["stop_serving_version"] = data["stopServingVersion"]
    if data.get("startServingReplacementVersion") is not None:
        out["start_serving_replacement_version"] = data[
            "startServingReplacementVersion"
        ]
    if data.get("clientStats") is not None:
        import capo_eks.types.client_stats

        out["client_stats"] = capo_eks.types.client_stats._deserialize_json(
            data["clientStats"]
        )
    return out
