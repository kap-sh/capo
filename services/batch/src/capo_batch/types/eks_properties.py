"""Generated from Smithy shape ``com.amazonaws.batch#EksProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.eks_pod_properties


class EksProperties(TypedDict, closed=True):
    pod_properties: NotRequired["capo_batch.types.eks_pod_properties.EksPodProperties"]
    """<p>The properties for the Kubernetes pod resources of a job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EksProperties) -> dict:
    out: dict = {}
    if "pod_properties" in value:
        import capo_batch.types.eks_pod_properties

        out["podProperties"] = capo_batch.types.eks_pod_properties._serialize_json(
            value["pod_properties"]
        )
    return out


def _deserialize_json(data: dict) -> EksProperties:
    out: EksProperties = {}  # type: ignore[typeddict-item]
    if data.get("podProperties") is not None:
        import capo_batch.types.eks_pod_properties

        out["pod_properties"] = capo_batch.types.eks_pod_properties._deserialize_json(
            data["podProperties"]
        )
    return out
