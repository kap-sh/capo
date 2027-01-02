"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#WorkerConfigurationRevisionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__long
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.__timestamp_iso8601


class WorkerConfigurationRevisionSummary(TypedDict, closed=True):
    creation_time: NotRequired[
        "capo_kafkaconnect.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time that a worker configuration revision was created.</p>"""
    description: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The description of a worker configuration revision.</p>"""
    revision: "capo_kafkaconnect.types.__long.__long"
    """<p>The revision of a worker configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkerConfigurationRevisionSummary:
    out: WorkerConfigurationRevisionSummary = {}  # type: ignore[typeddict-item]
    if data.get("creationTime") is not None:
        import capo_kafkaconnect.types.__timestamp_iso8601

        out["creation_time"] = (
            capo_kafkaconnect.types.__timestamp_iso8601._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    else:
        out["revision"] = 0
    return out
