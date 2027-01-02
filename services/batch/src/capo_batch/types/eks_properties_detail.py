"""Generated from Smithy shape ``com.amazonaws.batch#EksPropertiesDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.eks_pod_properties_detail


class EksPropertiesDetail(TypedDict, closed=True):
    pod_properties: NotRequired[
        "capo_batch.types.eks_pod_properties_detail.EksPodPropertiesDetail"
    ]
    """<p>The properties for the Kubernetes pod resources of a job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EksPropertiesDetail:
    out: EksPropertiesDetail = {}  # type: ignore[typeddict-item]
    if data.get("podProperties") is not None:
        import capo_batch.types.eks_pod_properties_detail

        out["pod_properties"] = (
            capo_batch.types.eks_pod_properties_detail._deserialize_json(
                data["podProperties"]
            )
        )
    return out
