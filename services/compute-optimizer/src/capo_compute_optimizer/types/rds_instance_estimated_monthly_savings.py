"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#RDSInstanceEstimatedMonthlySavings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.currency
    import capo_compute_optimizer.types.value


class RDSInstanceEstimatedMonthlySavings(TypedDict, closed=True):
    currency: NotRequired["capo_compute_optimizer.types.currency.Currency"]
    """<p> The currency of the estimated monthly savings. </p>"""
    value: "capo_compute_optimizer.types.value.Value"
    """<p> The value of the estimated monthly savings for DB instances. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RDSInstanceEstimatedMonthlySavings:
    out: RDSInstanceEstimatedMonthlySavings = {}  # type: ignore[typeddict-item]
    if data.get("currency") is not None:
        import capo_compute_optimizer.types.currency

        out["currency"] = (
            capo_compute_optimizer.types.currency._deserialize_aws_json_1_0(
                data["currency"]
            )
        )
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RDSInstanceEstimatedMonthlySavings:
    out: RDSInstanceEstimatedMonthlySavings = {}  # type: ignore[typeddict-item]
    if data.get("currency") is not None:
        import capo_compute_optimizer.types.currency

        out["currency"] = capo_compute_optimizer.types.currency._deserialize_cbor(
            data["currency"]
        )
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0
    return out
