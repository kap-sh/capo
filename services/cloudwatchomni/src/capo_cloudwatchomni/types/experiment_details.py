"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.experiment_arn
    import capo_cloudwatchomni.types.experiment_config
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_name
    import capo_cloudwatchomni.types.experiment_run_id
    import capo_cloudwatchomni.types.experiment_run_summary
    import capo_cloudwatchomni.types.experiment_target
    import capo_cloudwatchomni.types.experiment_type


class ExperimentDetails(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment."""
    experiment_arn: "capo_cloudwatchomni.types.experiment_arn.ExperimentArn"
    """The ARN of the experiment."""
    name: NotRequired["capo_cloudwatchomni.types.experiment_name.ExperimentName"]
    """The name of the experiment."""
    description: NotRequired["capo_cloudwatchomni.types.description.Description"]
    """The description of the experiment."""
    target: "capo_cloudwatchomni.types.experiment_target.ExperimentTarget"
    """What the experiment tests."""
    experiment_type: "capo_cloudwatchomni.types.experiment_type.ExperimentType"
    """The type of the experiment."""
    experiment_config: "capo_cloudwatchomni.types.experiment_config.ExperimentConfig"
    """The configuration for the experiment's type."""
    run_count: "int"
    """The number of runs of the experiment, including live control runs."""
    target_run_count: "int"
    """The number of runs of the experiment, excluding live control runs, which share the number of their target run."""
    latest_run: NotRequired[
        "capo_cloudwatchomni.types.experiment_run_summary.ExperimentRunSummary"
    ]
    """The most recently started run, including its verdict when it has a rule."""
    baseline_run_id: NotRequired[
        "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId"
    ]
    """The ID of the run chosen as the experiment's baseline with UpdateExperiment. Always a COMPLETED target run, never a live control run. Absent when no baseline is set; deleting that run clears it."""
    created_at: "datetime.datetime"
    """The time when the experiment was created."""
    updated_at: "datetime.datetime"
    """The time when the experiment was last updated."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentDetails) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    out["experimentArn"] = value["experiment_arn"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_cloudwatchomni.types.experiment_target

    out["target"] = capo_cloudwatchomni.types.experiment_target.serialize_cbor(
        value["target"]
    )
    import capo_cloudwatchomni.types.experiment_type

    out["experimentType"] = capo_cloudwatchomni.types.experiment_type.serialize_cbor(
        value["experiment_type"]
    )
    import capo_cloudwatchomni.types.experiment_config

    out["experimentConfig"] = (
        capo_cloudwatchomni.types.experiment_config.serialize_cbor(
            value["experiment_config"]
        )
    )
    out["runCount"] = value["run_count"]
    out["targetRunCount"] = value["target_run_count"]
    if "latest_run" in value:
        import capo_cloudwatchomni.types.experiment_run_summary

        out["latestRun"] = (
            capo_cloudwatchomni.types.experiment_run_summary.serialize_cbor(
                value["latest_run"]
            )
        )
    if "baseline_run_id" in value:
        out["baselineRunId"] = value["baseline_run_id"]
    import capo_cloudwatchomni.types._prelude.timestamp

    out["createdAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["updatedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    return out


def deserialize_cbor(data: dict) -> ExperimentDetails:
    out: ExperimentDetails = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
    if data.get("experimentArn") is not None:
        out["experiment_arn"] = data["experimentArn"]
    else:
        out["experiment_arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("target") is not None:
        import capo_cloudwatchomni.types.experiment_target

        out["target"] = capo_cloudwatchomni.types.experiment_target.deserialize_cbor(
            data["target"]
        )
    else:
        raise DeserializationError("ExperimentDetails.target required")
    if data.get("experimentType") is not None:
        import capo_cloudwatchomni.types.experiment_type

        out["experiment_type"] = (
            capo_cloudwatchomni.types.experiment_type.deserialize_cbor(
                data["experimentType"]
            )
        )
    else:
        import typing

        out["experiment_type"] = typing.cast(
            "capo_cloudwatchomni.types.experiment_type.ExperimentType", ""
        )
    if data.get("experimentConfig") is not None:
        import capo_cloudwatchomni.types.experiment_config

        out["experiment_config"] = (
            capo_cloudwatchomni.types.experiment_config.deserialize_cbor(
                data["experimentConfig"]
            )
        )
    else:
        out["experiment_config"] = {"$unknown": {"name": ""}}
    if data.get("runCount") is not None:
        out["run_count"] = data["runCount"]
    else:
        out["run_count"] = 0
    if data.get("targetRunCount") is not None:
        out["target_run_count"] = data["targetRunCount"]
    else:
        out["target_run_count"] = 0
    if data.get("latestRun") is not None:
        import capo_cloudwatchomni.types.experiment_run_summary

        out["latest_run"] = (
            capo_cloudwatchomni.types.experiment_run_summary.deserialize_cbor(
                data["latestRun"]
            )
        )
    if data.get("baselineRunId") is not None:
        out["baseline_run_id"] = data["baselineRunId"]
    if data.get("createdAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["created_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["updated_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def redact_sensitive(value: ExperimentDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "latest_run" in value:
        import capo_cloudwatchomni.types.experiment_run_summary

        out["latest_run"] = (
            capo_cloudwatchomni.types.experiment_run_summary.redact_sensitive(
                value["latest_run"]
            )
        )
    return out
