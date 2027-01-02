"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListExperimentsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.experiment_type
    import capo_cloudwatchomni.types.next_token


class ListExperimentsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """The maximum number of experiments to return in one page, from 1 to 100. Defaults to 50."""
    next_token: NotRequired["capo_cloudwatchomni.types.next_token.NextToken"]
    """A token to retrieve the next page of results."""
    experiment_type: NotRequired[
        "capo_cloudwatchomni.types.experiment_type.ExperimentType"
    ]
    """Filter by experiment type."""
    target_service_name: NotRequired["str"]
    """Filter by target service name."""
    created_after: NotRequired["datetime.datetime"]
    """Returns only experiments created after this time."""
    created_before: NotRequired["datetime.datetime"]
    """Returns only experiments created before this time."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListExperimentsInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "experiment_type" in value:
        import capo_cloudwatchomni.types.experiment_type

        out["experimentType"] = (
            capo_cloudwatchomni.types.experiment_type._serialize_cbor(
                value["experiment_type"]
            )
        )
    if "target_service_name" in value:
        out["targetServiceName"] = value["target_service_name"]
    if "created_after" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["createdAfter"] = (
            capo_cloudwatchomni.types._prelude.timestamp._serialize_cbor(
                value["created_after"]
            )
        )
    if "created_before" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["createdBefore"] = (
            capo_cloudwatchomni.types._prelude.timestamp._serialize_cbor(
                value["created_before"]
            )
        )
    return out
