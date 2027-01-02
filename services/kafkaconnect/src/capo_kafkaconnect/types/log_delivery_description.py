"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#LogDeliveryDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.worker_log_delivery_description


class LogDeliveryDescription(TypedDict, closed=True):
    worker_log_delivery: NotRequired[
        "capo_kafkaconnect.types.worker_log_delivery_description.WorkerLogDeliveryDescription"
    ]
    """<p>The workers can send worker logs to different destination types. This configuration specifies the details of these destinations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogDeliveryDescription:
    out: LogDeliveryDescription = {}  # type: ignore[typeddict-item]
    if data.get("workerLogDelivery") is not None:
        import capo_kafkaconnect.types.worker_log_delivery_description

        out["worker_log_delivery"] = (
            capo_kafkaconnect.types.worker_log_delivery_description._deserialize_json(
                data["workerLogDelivery"]
            )
        )
    return out
