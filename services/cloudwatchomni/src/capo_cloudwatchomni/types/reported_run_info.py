"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ReportedRunInfo``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.control_source
    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.experiment_evaluator_list
    import capo_cloudwatchomni.types.experiment_producer
    import capo_cloudwatchomni.types.experiment_rule
    import capo_cloudwatchomni.types.experiment_run_dataset
    import capo_cloudwatchomni.types.run_metadata_map
    import capo_cloudwatchomni.types.target_config


class ReportedRunInfo(TypedDict, closed=True):
    producer: "capo_cloudwatchomni.types.experiment_producer.ExperimentProducer"
    """The tool or system that runs the cases and reports their results."""
    rule: NotRequired["capo_cloudwatchomni.types.experiment_rule.ExperimentRule"]
    """The rule to check the run against. Optional; with a rule, the run gets a verdict when it completes."""
    control: NotRequired["capo_cloudwatchomni.types.control_source.ControlSource"]
    """An earlier run to compare this run with. Only runId or latestPassed is supported (CONTROL_TARGET_UNSUPPORTED for target). Required by rules that use vsControl bounds or paired metrics."""
    evaluators: NotRequired[
        "capo_cloudwatchomni.types.experiment_evaluator_list.ExperimentEvaluatorList"
    ]
    """The evaluators the run is scored with, from 1 to 20. Required on the creating call. The rule and every reported case can name only these evaluators. Later calls must repeat it exactly or omit the run block (RUN_DEFINITION_MISMATCH)."""
    target: NotRequired["capo_cloudwatchomni.types.target_config.TargetConfig"]
    """The version of the experiment's target that the run tested. Must be the same kind as the experiment's target."""
    dataset: "capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset"
    """The dataset the run tested. Required on the creating call, with its identity and caseCount. Later calls must repeat it exactly or omit the run block (RUN_DEFINITION_MISMATCH)."""
    metadata: NotRequired["capo_cloudwatchomni.types.run_metadata_map.RunMetadataMap"]
    """Key-value facts about what the run tested, beyond the target and dataset versions."""
    description: NotRequired["capo_cloudwatchomni.types.description.Description"]
    """A description of what the run is for, up to 1024 characters with no control characters. Later calls must repeat it exactly or omit the run block (RUN_DEFINITION_MISMATCH)."""
    started_at: NotRequired["datetime.datetime"]
    """The time when the producer started the run, if it began before the first PutExperimentRunResults call."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ReportedRunInfo) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.experiment_producer

    out["producer"] = capo_cloudwatchomni.types.experiment_producer.serialize_cbor(
        value["producer"]
    )
    if "rule" in value:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.serialize_cbor(
            value["rule"]
        )
    if "control" in value:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.serialize_cbor(
            value["control"]
        )
    if "evaluators" in value:
        import capo_cloudwatchomni.types.experiment_evaluator_list

        out["evaluators"] = (
            capo_cloudwatchomni.types.experiment_evaluator_list.serialize_cbor(
                value["evaluators"]
            )
        )
    if "target" in value:
        import capo_cloudwatchomni.types.target_config

        out["target"] = capo_cloudwatchomni.types.target_config.serialize_cbor(
            value["target"]
        )
    import capo_cloudwatchomni.types.experiment_run_dataset

    out["dataset"] = capo_cloudwatchomni.types.experiment_run_dataset.serialize_cbor(
        value["dataset"]
    )
    if "metadata" in value:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.serialize_cbor(
            value["metadata"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "started_at" in value:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["startedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
            value["started_at"]
        )
    return out


def deserialize_cbor(data: dict) -> ReportedRunInfo:
    out: ReportedRunInfo = {}  # type: ignore[typeddict-item]
    if data.get("producer") is not None:
        import capo_cloudwatchomni.types.experiment_producer

        out["producer"] = (
            capo_cloudwatchomni.types.experiment_producer.deserialize_cbor(
                data["producer"]
            )
        )
    else:
        raise DeserializationError("ReportedRunInfo.producer required")
    if data.get("rule") is not None:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.deserialize_cbor(
            data["rule"]
        )
    if data.get("control") is not None:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.deserialize_cbor(
            data["control"]
        )
    if data.get("evaluators") is not None:
        import capo_cloudwatchomni.types.experiment_evaluator_list

        out["evaluators"] = (
            capo_cloudwatchomni.types.experiment_evaluator_list.deserialize_cbor(
                data["evaluators"]
            )
        )
    if data.get("target") is not None:
        import capo_cloudwatchomni.types.target_config

        out["target"] = capo_cloudwatchomni.types.target_config.deserialize_cbor(
            data["target"]
        )
    if data.get("dataset") is not None:
        import capo_cloudwatchomni.types.experiment_run_dataset

        out["dataset"] = (
            capo_cloudwatchomni.types.experiment_run_dataset.deserialize_cbor(
                data["dataset"]
            )
        )
    else:
        raise DeserializationError("ReportedRunInfo.dataset required")
    if data.get("metadata") is not None:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.deserialize_cbor(
            data["metadata"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("startedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["started_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["startedAt"]
            )
        )
    return out


def redact_sensitive(value: ReportedRunInfo) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rule" in value:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.redact_sensitive(
            value["rule"]
        )
    if "control" in value:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.redact_sensitive(
            value["control"]
        )
    if "target" in value:
        import capo_cloudwatchomni.types.target_config

        out["target"] = capo_cloudwatchomni.types.target_config.redact_sensitive(
            value["target"]
        )
    if "metadata" in value:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.redact_sensitive(
            value["metadata"]
        )
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
