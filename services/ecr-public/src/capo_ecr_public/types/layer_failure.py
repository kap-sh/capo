"""Generated from Smithy shape ``com.amazonaws.ecrpublic#LayerFailure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr_public.types.batched_operation_layer_digest
    import capo_ecr_public.types.layer_failure_code
    import capo_ecr_public.types.layer_failure_reason


class LayerFailure(TypedDict, closed=True):
    layer_digest: NotRequired[
        "capo_ecr_public.types.batched_operation_layer_digest.BatchedOperationLayerDigest"
    ]
    """<p>The layer digest that's associated with the failure.</p>"""
    failure_code: NotRequired[
        "capo_ecr_public.types.layer_failure_code.LayerFailureCode"
    ]
    """<p>The failure code that's associated with the failure.</p>"""
    failure_reason: NotRequired[
        "capo_ecr_public.types.layer_failure_reason.LayerFailureReason"
    ]
    """<p>The reason for the failure.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LayerFailure:
    out: LayerFailure = {}  # type: ignore[typeddict-item]
    if data.get("layerDigest") is not None:
        out["layer_digest"] = data["layerDigest"]
    if data.get("failureCode") is not None:
        import capo_ecr_public.types.layer_failure_code

        out["failure_code"] = (
            capo_ecr_public.types.layer_failure_code._deserialize_aws_json_1_1(
                data["failureCode"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    return out
