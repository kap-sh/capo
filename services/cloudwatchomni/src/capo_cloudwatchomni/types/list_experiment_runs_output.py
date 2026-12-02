"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ListExperimentRunsOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_run_summary_list
    import capo_cloudwatchomni.types.next_token


class ListExperimentRunsOutput(TypedDict, closed=True):
    items: (
        "capo_cloudwatchomni.types.experiment_run_summary_list.ExperimentRunSummaryList"
    )
    """The summaries of the experiment's runs on this page, newest first."""
    next_token: NotRequired["capo_cloudwatchomni.types.next_token.NextToken"]
    """A token to retrieve the next page of results, or null if there are no more results."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListExperimentRunsOutput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.experiment_run_summary_list

    out["items"] = capo_cloudwatchomni.types.experiment_run_summary_list.serialize_cbor(
        value["items"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListExperimentRunsOutput:
    out: ListExperimentRunsOutput = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_cloudwatchomni.types.experiment_run_summary_list

        out["items"] = (
            capo_cloudwatchomni.types.experiment_run_summary_list.deserialize_cbor(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: ListExperimentRunsOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_cloudwatchomni.types.experiment_run_summary_list

        out["items"] = (
            capo_cloudwatchomni.types.experiment_run_summary_list.redact_sensitive(
                value["items"]
            )
        )
    return out
