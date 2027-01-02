"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Queue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer
    import capo_mediaconvert.types.__integer_min0
    import capo_mediaconvert.types.__list_of_service_override
    import capo_mediaconvert.types.__string
    import capo_mediaconvert.types.__timestamp_unix
    import capo_mediaconvert.types.pricing_plan
    import capo_mediaconvert.types.queue_status
    import capo_mediaconvert.types.reservation_plan
    import capo_mediaconvert.types.type


class Queue(TypedDict, closed=True):
    arn: NotRequired["capo_mediaconvert.types.__string.__string"]
    """An identifier for this resource that is unique within all of AWS."""
    concurrent_jobs: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The maximum number of jobs your queue can process concurrently."""
    created_at: NotRequired["capo_mediaconvert.types.__timestamp_unix.__timestampUnix"]
    """The timestamp in epoch seconds for when you created the queue."""
    description: NotRequired["capo_mediaconvert.types.__string.__string"]
    """An optional description that you create for each queue."""
    last_updated: NotRequired[
        "capo_mediaconvert.types.__timestamp_unix.__timestampUnix"
    ]
    """The timestamp in epoch seconds for when you most recently updated the queue."""
    maximum_concurrent_feeds: NotRequired[
        "capo_mediaconvert.types.__integer_min0.__integerMin0"
    ]
    """Specify the maximum number of Elemental Inference feeds MediaConvert can process concurrently."""
    name: NotRequired["capo_mediaconvert.types.__string.__string"]
    """A name that you create for each queue. Each name must be unique within your account."""
    pricing_plan: NotRequired["capo_mediaconvert.types.pricing_plan.PricingPlan"]
    """Specifies whether the pricing plan for the queue is on-demand or reserved. For on-demand, you pay per minute, billed in increments of .01 minute. For reserved, you pay for the transcoding capacity of the entire queue, regardless of how much or how little you use it. Reserved pricing requires a 12-month commitment."""
    progressing_jobs_count: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The estimated number of jobs with a PROGRESSING status."""
    reservation_plan: NotRequired[
        "capo_mediaconvert.types.reservation_plan.ReservationPlan"
    ]
    """Details about the pricing plan for your reserved queue. Required for reserved queues and not applicable to on-demand queues."""
    service_overrides: NotRequired[
        "capo_mediaconvert.types.__list_of_service_override.__listOfServiceOverride"
    ]
    """A list of any service overrides applied by MediaConvert to the settings that you have configured. If you see any overrides, we recommend that you contact AWS Support."""
    status: NotRequired["capo_mediaconvert.types.queue_status.QueueStatus"]
    """Queues can be ACTIVE or PAUSED. If you pause a queue, the service won't begin processing jobs in that queue. Jobs that are running when you pause the queue continue to run until they finish or result in an error."""
    submitted_jobs_count: NotRequired["capo_mediaconvert.types.__integer.__integer"]
    """The estimated number of jobs with a SUBMITTED status."""
    type: NotRequired["capo_mediaconvert.types.type.Type"]
    """Specifies whether this on-demand queue is system or custom. System queues are built in. You can't modify or delete system queues. You can create and modify custom queues."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Queue:
    out: Queue = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("concurrentJobs") is not None:
        out["concurrent_jobs"] = data["concurrentJobs"]
    if data.get("createdAt") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["created_at"] = capo_mediaconvert.types.__timestamp_unix._deserialize_json(
            data["createdAt"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("lastUpdated") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["last_updated"] = (
            capo_mediaconvert.types.__timestamp_unix._deserialize_json(
                data["lastUpdated"]
            )
        )
    if data.get("maximumConcurrentFeeds") is not None:
        out["maximum_concurrent_feeds"] = data["maximumConcurrentFeeds"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("pricingPlan") is not None:
        import capo_mediaconvert.types.pricing_plan

        out["pricing_plan"] = capo_mediaconvert.types.pricing_plan._deserialize_json(
            data["pricingPlan"]
        )
    if data.get("progressingJobsCount") is not None:
        out["progressing_jobs_count"] = data["progressingJobsCount"]
    if data.get("reservationPlan") is not None:
        import capo_mediaconvert.types.reservation_plan

        out["reservation_plan"] = (
            capo_mediaconvert.types.reservation_plan._deserialize_json(
                data["reservationPlan"]
            )
        )
    if data.get("serviceOverrides") is not None:
        import capo_mediaconvert.types.__list_of_service_override

        out["service_overrides"] = (
            capo_mediaconvert.types.__list_of_service_override._deserialize_json(
                data["serviceOverrides"]
            )
        )
    if data.get("status") is not None:
        import capo_mediaconvert.types.queue_status

        out["status"] = capo_mediaconvert.types.queue_status._deserialize_json(
            data["status"]
        )
    if data.get("submittedJobsCount") is not None:
        out["submitted_jobs_count"] = data["submittedJobsCount"]
    if data.get("type") is not None:
        import capo_mediaconvert.types.type

        out["type"] = capo_mediaconvert.types.type._deserialize_json(data["type"])
    return out
