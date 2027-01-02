"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#UniversalTargetParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.string
    import capo_eventbridgev2.types.universal_target_input


class UniversalTargetParameters(TypedDict, closed=True):
    input: "capo_eventbridgev2.types.universal_target_input.UniversalTargetInput"
    """<p>JSON string or JSONata expression that produces the API request. Supports {% ... %} JSONata expressions for dynamic values from the event.</p>"""
    invocation_timeout_seconds: NotRequired["capo_eventbridgev2.types.string.String"]
    """<p>Timeout in seconds for each invocation of the target (1-30, default 30). Must be a literal integer; JSONata expressions are not supported for this field. String-typed to match the other targets' timeout fields. Defaults to 30s when unset.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UniversalTargetParameters) -> dict:
    out: dict = {}
    out["Input"] = value["input"]
    if "invocation_timeout_seconds" in value:
        out["InvocationTimeoutSeconds"] = value["invocation_timeout_seconds"]
    return out


def _deserialize_cbor(data: dict) -> UniversalTargetParameters:
    out: UniversalTargetParameters = {}  # type: ignore[typeddict-item]
    if data.get("Input") is not None:
        out["input"] = data["Input"]
    else:
        out["input"] = ""
    if data.get("InvocationTimeoutSeconds") is not None:
        out["invocation_timeout_seconds"] = data["InvocationTimeoutSeconds"]
    return out
