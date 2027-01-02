"""Generated from Smithy shape ``com.amazonaws.connecthealth#MedicalScribePeriodontalChartEvent``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_connecthealth._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_connecthealth.types.periodontal_review_list
    import capo_connecthealth.types.periodontal_tooth_list


class MedicalScribePeriodontalChartEvent(TypedDict, closed=True):
    snapshot_version: "int"
    """<p>The version of this snapshot. Versions increase within a session and can skip values. Keep the snapshot with the highest version and ignore any event whose version is not higher, including after you reconnect to the session. Versions of checklist events and periodontal chart events are independent.</p>"""
    teeth: "capo_connecthealth.types.periodontal_tooth_list.PeriodontalToothList"
    """<p>The teeth that have a recorded value or are marked missing, in ascending <code>toothNumber</code> order.</p>"""
    review_items: NotRequired[
        "capo_connecthealth.types.periodontal_review_list.PeriodontalReviewList"
    ]
    """<p>Items that need the clinician's confirmation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MedicalScribePeriodontalChartEvent:
    out: MedicalScribePeriodontalChartEvent = {}  # type: ignore[typeddict-item]
    if data.get("snapshotVersion") is not None:
        out["snapshot_version"] = data["snapshotVersion"]
    else:
        out["snapshot_version"] = 0
    if data.get("teeth") is not None:
        import capo_connecthealth.types.periodontal_tooth_list

        out["teeth"] = (
            capo_connecthealth.types.periodontal_tooth_list._deserialize_json(
                data["teeth"]
            )
        )
    else:
        out["teeth"] = []
    if data.get("reviewItems") is not None:
        import capo_connecthealth.types.periodontal_review_list

        out["review_items"] = (
            capo_connecthealth.types.periodontal_review_list._deserialize_json(
                data["reviewItems"]
            )
        )
    return out


def _deserialize_event_json(message: Message) -> MedicalScribePeriodontalChartEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: MedicalScribePeriodontalChartEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out


def _redact_sensitive(value: MedicalScribePeriodontalChartEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "teeth" in value:
        import capo_connecthealth.types.periodontal_tooth_list

        out["teeth"] = (
            capo_connecthealth.types.periodontal_tooth_list._redact_sensitive(
                value["teeth"]
            )
        )
    if "review_items" in value:
        import capo_connecthealth.types.periodontal_review_list

        out["review_items"] = (
            capo_connecthealth.types.periodontal_review_list._redact_sensitive(
                value["review_items"]
            )
        )
    return out
