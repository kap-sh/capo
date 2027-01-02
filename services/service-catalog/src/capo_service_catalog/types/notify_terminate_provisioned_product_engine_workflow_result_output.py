"""Generated from Smithy shape ``com.amazonaws.servicecatalog#NotifyTerminateProvisionedProductEngineWorkflowResultOutput``."""

from typing_extensions import TypedDict


class NotifyTerminateProvisionedProductEngineWorkflowResultOutput(
    TypedDict, closed=True
):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> NotifyTerminateProvisionedProductEngineWorkflowResultOutput:
    out: NotifyTerminateProvisionedProductEngineWorkflowResultOutput = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(
    data: dict,
) -> NotifyTerminateProvisionedProductEngineWorkflowResultOutput:
    out: NotifyTerminateProvisionedProductEngineWorkflowResultOutput = {}  # type: ignore[typeddict-item]
    return out
