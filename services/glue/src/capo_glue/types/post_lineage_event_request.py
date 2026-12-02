"""Generated from Smithy shape ``com.amazonaws.glue#PostLineageEventRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.lineage_event


class PostLineageEventRequest(TypedDict, closed=True):
    event: "capo_glue.types.lineage_event.LineageEvent"
    """<p>The lineage event that you want to post, in OpenLineage format. Supported event types are run events and dataset events.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PostLineageEventRequest) -> dict:
    out: dict = {}
    out["Event"] = value["event"]
    return out


def deserialize_aws_json_1_1(data: dict) -> PostLineageEventRequest:
    out: PostLineageEventRequest = {}  # type: ignore[typeddict-item]
    if data.get("Event") is not None:
        out["event"] = data["Event"]
    else:
        out["event"] = ""
    return out


def redact_sensitive(value: PostLineageEventRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "event" in value:
        out["event"] = "*** Sensitive Data Redacted ***"
    return out
