"""Generated from Smithy shape ``com.amazonaws.fms#PartialMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.reference_rule
    import capo_fms.types.target_violation_reasons


class PartialMatch(TypedDict, closed=True):
    reference: NotRequired["capo_fms.types.reference_rule.ReferenceRule"]
    """<p>The reference rule from the primary security group of the Firewall Manager policy.</p>"""
    target_violation_reasons: NotRequired[
        "capo_fms.types.target_violation_reasons.TargetViolationReasons"
    ]
    """<p>The violation reason.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PartialMatch:
    out: PartialMatch = {}  # type: ignore[typeddict-item]
    if data.get("Reference") is not None:
        out["reference"] = data["Reference"]
    if data.get("TargetViolationReasons") is not None:
        import capo_fms.types.target_violation_reasons

        out["target_violation_reasons"] = (
            capo_fms.types.target_violation_reasons._deserialize_aws_json_1_1(
                data["TargetViolationReasons"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PartialMatch:
    out: PartialMatch = {}  # type: ignore[typeddict-item]
    if data.get("Reference") is not None:
        out["reference"] = data["Reference"]
    if data.get("TargetViolationReasons") is not None:
        import capo_fms.types.target_violation_reasons

        out["target_violation_reasons"] = (
            capo_fms.types.target_violation_reasons._deserialize_cbor(
                data["TargetViolationReasons"]
            )
        )
    return out
