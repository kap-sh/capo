"""Generated from Smithy shape ``com.amazonaws.xray#ResponseTimeRootCause``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.nullable_boolean
    import capo_xray.types.response_time_root_cause_services


class ResponseTimeRootCause(TypedDict, closed=True):
    services: NotRequired[
        "capo_xray.types.response_time_root_cause_services.ResponseTimeRootCauseServices"
    ]
    """<p>A list of corresponding services. A service identifies a segment and contains a name, account ID, type, and inferred flag.</p>"""
    client_impacting: NotRequired["capo_xray.types.nullable_boolean.NullableBoolean"]
    """<p>A flag that denotes that the root cause impacts the trace client.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResponseTimeRootCause:
    out: ResponseTimeRootCause = {}  # type: ignore[typeddict-item]
    if data.get("Services") is not None:
        import capo_xray.types.response_time_root_cause_services

        out["services"] = (
            capo_xray.types.response_time_root_cause_services._deserialize_json(
                data["Services"]
            )
        )
    if data.get("ClientImpacting") is not None:
        out["client_impacting"] = data["ClientImpacting"]
    return out
