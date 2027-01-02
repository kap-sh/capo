"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribePiiEntitiesDetectionJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.pii_entities_detection_job_properties


class DescribePiiEntitiesDetectionJobResponse(TypedDict, closed=True):
    pii_entities_detection_job_properties: NotRequired[
        "capo_comprehend.types.pii_entities_detection_job_properties.PiiEntitiesDetectionJobProperties"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePiiEntitiesDetectionJobResponse:
    out: DescribePiiEntitiesDetectionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("PiiEntitiesDetectionJobProperties") is not None:
        import capo_comprehend.types.pii_entities_detection_job_properties

        out["pii_entities_detection_job_properties"] = (
            capo_comprehend.types.pii_entities_detection_job_properties._deserialize_aws_json_1_1(
                data["PiiEntitiesDetectionJobProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribePiiEntitiesDetectionJobResponse:
    out: DescribePiiEntitiesDetectionJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("PiiEntitiesDetectionJobProperties") is not None:
        import capo_comprehend.types.pii_entities_detection_job_properties

        out["pii_entities_detection_job_properties"] = (
            capo_comprehend.types.pii_entities_detection_job_properties._deserialize_cbor(
                data["PiiEntitiesDetectionJobProperties"]
            )
        )
    return out
