"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#DescribeICD10CMInferenceJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehendmedical.types.comprehend_medical_async_job_properties


class DescribeICD10CMInferenceJobResponse(TypedDict, closed=True):
    comprehend_medical_async_job_properties: NotRequired[
        "capo_comprehendmedical.types.comprehend_medical_async_job_properties.ComprehendMedicalAsyncJobProperties"
    ]
    """<p>An object that contains the properties associated with a detection job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeICD10CMInferenceJobResponse:
    out: DescribeICD10CMInferenceJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComprehendMedicalAsyncJobProperties") is not None:
        import capo_comprehendmedical.types.comprehend_medical_async_job_properties

        out["comprehend_medical_async_job_properties"] = (
            capo_comprehendmedical.types.comprehend_medical_async_job_properties._deserialize_aws_json_1_1(
                data["ComprehendMedicalAsyncJobProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeICD10CMInferenceJobResponse:
    out: DescribeICD10CMInferenceJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComprehendMedicalAsyncJobProperties") is not None:
        import capo_comprehendmedical.types.comprehend_medical_async_job_properties

        out["comprehend_medical_async_job_properties"] = (
            capo_comprehendmedical.types.comprehend_medical_async_job_properties._deserialize_cbor(
                data["ComprehendMedicalAsyncJobProperties"]
            )
        )
    return out
