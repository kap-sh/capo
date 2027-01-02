"""Generated from Smithy shape ``com.amazonaws.pipes#UpdatePipeSourceDynamoDBStreamParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pipes.types.dead_letter_config
    import capo_pipes.types.limit_max10
    import capo_pipes.types.limit_max10000
    import capo_pipes.types.maximum_batching_window_in_seconds
    import capo_pipes.types.maximum_record_age_in_seconds
    import capo_pipes.types.maximum_retry_attempts_esm
    import capo_pipes.types.on_partial_batch_item_failure_streams


class UpdatePipeSourceDynamoDBStreamParameters(TypedDict, closed=True):
    batch_size: NotRequired["capo_pipes.types.limit_max10000.LimitMax10000"]
    """<p>The maximum number of records to include in each batch.</p>"""
    dead_letter_config: NotRequired[
        "capo_pipes.types.dead_letter_config.DeadLetterConfig"
    ]
    """<p>Define the target queue to send dead-letter queue events to.</p>"""
    on_partial_batch_item_failure: NotRequired[
        "capo_pipes.types.on_partial_batch_item_failure_streams.OnPartialBatchItemFailureStreams"
    ]
    """<p>Define how to handle item process failures. <code>AUTOMATIC_BISECT</code> halves each batch and retry each half until all the records are processed or there is one failed message left in the batch.</p>"""
    maximum_batching_window_in_seconds: NotRequired[
        "capo_pipes.types.maximum_batching_window_in_seconds.MaximumBatchingWindowInSeconds"
    ]
    """<p>The maximum length of a time to wait for events.</p>"""
    maximum_record_age_in_seconds: NotRequired[
        "capo_pipes.types.maximum_record_age_in_seconds.MaximumRecordAgeInSeconds"
    ]
    """<p>Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, EventBridge never discards old records. </p>"""
    maximum_retry_attempts: NotRequired[
        "capo_pipes.types.maximum_retry_attempts_esm.MaximumRetryAttemptsESM"
    ]
    """<p>Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, EventBridge retries failed records until the record expires in the event source.</p>"""
    parallelization_factor: NotRequired["capo_pipes.types.limit_max10.LimitMax10"]
    """<p>The number of batches to process concurrently from each shard. The default value is 1.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePipeSourceDynamoDBStreamParameters) -> dict:
    out: dict = {}
    if "batch_size" in value:
        out["BatchSize"] = value["batch_size"]
    if "dead_letter_config" in value:
        import capo_pipes.types.dead_letter_config

        out["DeadLetterConfig"] = capo_pipes.types.dead_letter_config._serialize_json(
            value["dead_letter_config"]
        )
    if "on_partial_batch_item_failure" in value:
        out["OnPartialBatchItemFailure"] = value["on_partial_batch_item_failure"]
    if "maximum_batching_window_in_seconds" in value:
        out["MaximumBatchingWindowInSeconds"] = value[
            "maximum_batching_window_in_seconds"
        ]
    if "maximum_record_age_in_seconds" in value:
        out["MaximumRecordAgeInSeconds"] = value["maximum_record_age_in_seconds"]
    if "maximum_retry_attempts" in value:
        out["MaximumRetryAttempts"] = value["maximum_retry_attempts"]
    if "parallelization_factor" in value:
        out["ParallelizationFactor"] = value["parallelization_factor"]
    return out
