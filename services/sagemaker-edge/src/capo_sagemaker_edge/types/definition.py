"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#Definition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.checksum
    import capo_sagemaker_edge.types.entity_name
    import capo_sagemaker_edge.types.model_state
    import capo_sagemaker_edge.types.s3_uri


class Definition(TypedDict, closed=True):
    model_handle: NotRequired["capo_sagemaker_edge.types.entity_name.EntityName"]
    """<p>The unique model handle.</p>"""
    s3_url: NotRequired["capo_sagemaker_edge.types.s3_uri.S3Uri"]
    """<p>The absolute S3 location of the model.</p>"""
    checksum: NotRequired["capo_sagemaker_edge.types.checksum.Checksum"]
    """<p>The checksum information of the model.</p>"""
    state: NotRequired["capo_sagemaker_edge.types.model_state.ModelState"]
    """<p>The desired state of the model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Definition:
    out: Definition = {}  # type: ignore[typeddict-item]
    if data.get("ModelHandle") is not None:
        out["model_handle"] = data["ModelHandle"]
    if data.get("S3Url") is not None:
        out["s3_url"] = data["S3Url"]
    if data.get("Checksum") is not None:
        import capo_sagemaker_edge.types.checksum

        out["checksum"] = capo_sagemaker_edge.types.checksum._deserialize_json(
            data["Checksum"]
        )
    if data.get("State") is not None:
        import capo_sagemaker_edge.types.model_state

        out["state"] = capo_sagemaker_edge.types.model_state._deserialize_json(
            data["State"]
        )
    return out
