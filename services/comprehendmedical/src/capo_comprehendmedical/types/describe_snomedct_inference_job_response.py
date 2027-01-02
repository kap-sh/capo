"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#DescribeSNOMEDCTInferenceJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehendmedical.types.comprehend_medical_async_job_properties


class DescribeSNOMEDCTInferenceJobResponse(TypedDict, closed=True):
    comprehend_medical_async_job_properties: NotRequired[
        "capo_comprehendmedical.types.comprehend_medical_async_job_properties.ComprehendMedicalAsyncJobProperties"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSNOMEDCTInferenceJobResponse:
    out: DescribeSNOMEDCTInferenceJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComprehendMedicalAsyncJobProperties") is not None:
        import capo_comprehendmedical.types.comprehend_medical_async_job_properties

        out["comprehend_medical_async_job_properties"] = (
            capo_comprehendmedical.types.comprehend_medical_async_job_properties._deserialize_aws_json_1_1(
                data["ComprehendMedicalAsyncJobProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeSNOMEDCTInferenceJobResponse:
    out: DescribeSNOMEDCTInferenceJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComprehendMedicalAsyncJobProperties") is not None:
        import capo_comprehendmedical.types.comprehend_medical_async_job_properties

        out["comprehend_medical_async_job_properties"] = (
            capo_comprehendmedical.types.comprehend_medical_async_job_properties._deserialize_cbor(
                data["ComprehendMedicalAsyncJobProperties"]
            )
        )
    return out
