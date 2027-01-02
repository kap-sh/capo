"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetEventResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.event


class GetEventResult(TypedDict, closed=True):
    event: NotRequired["capo_frauddetector.types.event.Event"]
    """<p>The details of the event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetEventResult:
    out: GetEventResult = {}  # type: ignore[typeddict-item]
    if data.get("event") is not None:
        import capo_frauddetector.types.event

        out["event"] = capo_frauddetector.types.event._deserialize_aws_json_1_1(
            data["event"]
        )
    return out


def _redact_sensitive(value: GetEventResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "event" in value:
        import capo_frauddetector.types.event

        out["event"] = capo_frauddetector.types.event._redact_sensitive(value["event"])
    return out
