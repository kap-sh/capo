"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#CreatePlanResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.plan


class CreatePlanResponse(TypedDict, closed=True):
    plan: NotRequired["capo_arc_region_switch.types.plan.Plan"]
    """<p>The details of the created Region switch plan.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreatePlanResponse:
    out: CreatePlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("plan") is not None:
        import capo_arc_region_switch.types.plan

        out["plan"] = capo_arc_region_switch.types.plan._deserialize_aws_json_1_0(
            data["plan"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreatePlanResponse:
    out: CreatePlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("plan") is not None:
        import capo_arc_region_switch.types.plan

        out["plan"] = capo_arc_region_switch.types.plan._deserialize_cbor(data["plan"])
    return out


def _redact_sensitive(value: CreatePlanResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "plan" in value:
        import capo_arc_region_switch.types.plan

        out["plan"] = capo_arc_region_switch.types.plan._redact_sensitive(value["plan"])
    return out
