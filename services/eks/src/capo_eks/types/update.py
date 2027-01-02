"""Generated from Smithy shape ``com.amazonaws.eks#Update``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.cancellation
    import capo_eks.types.error_details
    import capo_eks.types.string
    import capo_eks.types.timestamp
    import capo_eks.types.update_params
    import capo_eks.types.update_status
    import capo_eks.types.update_type


class Update(TypedDict, closed=True):
    id: NotRequired["capo_eks.types.string.String"]
    """<p>A UUID that is used to track the update.</p>"""
    status: NotRequired["capo_eks.types.update_status.UpdateStatus"]
    """<p>The current status of the update.</p>"""
    type: NotRequired["capo_eks.types.update_type.UpdateType"]
    """<p>The type of the update.</p> <p>A <code>PlatformVersionUpdate</code> is an update that Amazon EKS applies to the platform version of your cluster. Amazon EKS starts these updates; you don't request them. The update parameters contain the Kubernetes version of the cluster (<code>Version</code>), the new platform version (<code>PlatformVersion</code>), and the platform version before the update (<code>PreviousPlatformVersion</code>).</p>"""
    params: NotRequired["capo_eks.types.update_params.UpdateParams"]
    """<p>A key-value map that contains the parameters associated with the update.</p>"""
    created_at: NotRequired["capo_eks.types.timestamp.Timestamp"]
    """<p>The Unix epoch timestamp at object creation.</p>"""
    errors: NotRequired["capo_eks.types.error_details.ErrorDetails"]
    """<p>Any errors associated with a <code>Failed</code> update.</p>"""
    cancellation: NotRequired["capo_eks.types.cancellation.Cancellation"]
    """<p>The latest cancellation information for the update. This field is present only if any cancellation is attempted for the update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Update:
    out: Update = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("status") is not None:
        import capo_eks.types.update_status

        out["status"] = capo_eks.types.update_status._deserialize_json(data["status"])
    if data.get("type") is not None:
        import capo_eks.types.update_type

        out["type"] = capo_eks.types.update_type._deserialize_json(data["type"])
    if data.get("params") is not None:
        import capo_eks.types.update_params

        out["params"] = capo_eks.types.update_params._deserialize_json(data["params"])
    if data.get("createdAt") is not None:
        import capo_eks.types.timestamp

        out["created_at"] = capo_eks.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("errors") is not None:
        import capo_eks.types.error_details

        out["errors"] = capo_eks.types.error_details._deserialize_json(data["errors"])
    if data.get("cancellation") is not None:
        import capo_eks.types.cancellation

        out["cancellation"] = capo_eks.types.cancellation._deserialize_json(
            data["cancellation"]
        )
    return out
