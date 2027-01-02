"""Generated from Smithy shape ``com.amazonaws.xray#FaultRootCause``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.fault_root_cause_services
    import capo_xray.types.nullable_boolean


class FaultRootCause(TypedDict, closed=True):
    services: NotRequired[
        "capo_xray.types.fault_root_cause_services.FaultRootCauseServices"
    ]
    """<p>A list of corresponding services. A service identifies a segment and it contains a name, account ID, type, and inferred flag.</p>"""
    client_impacting: NotRequired["capo_xray.types.nullable_boolean.NullableBoolean"]
    """<p>A flag that denotes that the root cause impacts the trace client.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FaultRootCause:
    out: FaultRootCause = {}  # type: ignore[typeddict-item]
    if data.get("Services") is not None:
        import capo_xray.types.fault_root_cause_services

        out["services"] = capo_xray.types.fault_root_cause_services._deserialize_json(
            data["Services"]
        )
    if data.get("ClientImpacting") is not None:
        out["client_impacting"] = data["ClientImpacting"]
    return out
