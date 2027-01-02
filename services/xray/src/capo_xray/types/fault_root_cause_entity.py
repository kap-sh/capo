"""Generated from Smithy shape ``com.amazonaws.xray#FaultRootCauseEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.nullable_boolean
    import capo_xray.types.root_cause_exceptions
    import capo_xray.types.string


class FaultRootCauseEntity(TypedDict, closed=True):
    name: NotRequired["capo_xray.types.string.String"]
    """<p>The name of the entity.</p>"""
    exceptions: NotRequired["capo_xray.types.root_cause_exceptions.RootCauseExceptions"]
    """<p>The types and messages of the exceptions.</p>"""
    remote: NotRequired["capo_xray.types.nullable_boolean.NullableBoolean"]
    """<p>A flag that denotes a remote subsegment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FaultRootCauseEntity:
    out: FaultRootCauseEntity = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Exceptions") is not None:
        import capo_xray.types.root_cause_exceptions

        out["exceptions"] = capo_xray.types.root_cause_exceptions._deserialize_json(
            data["Exceptions"]
        )
    if data.get("Remote") is not None:
        out["remote"] = data["Remote"]
    return out
