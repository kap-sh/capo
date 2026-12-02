"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#StartExperimentRunInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.control_source
    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.experiment_evaluator_list
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_rule
    import capo_cloudwatchomni.types.experiment_run_dataset
    import capo_cloudwatchomni.types.run_metadata_map
    import capo_cloudwatchomni.types.target_config


class StartExperimentRunInput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment to start the run in."""
    client_token: NotRequired["capo_cloudwatchomni.types.client_token.ClientToken"]
    """Idempotency token for safe retries. Repeated requests with the same token return the original run instead of starting another."""
    rule: NotRequired["capo_cloudwatchomni.types.experiment_rule.ExperimentRule"]
    """An optional rule. When present, the run gets a verdict when it ends."""
    evaluators: (
        "capo_cloudwatchomni.types.experiment_evaluator_list.ExperimentEvaluatorList"
    )
    """The evaluators to score the run with, from 1 to 10 for a hosted run. The run's rule can reference only these evaluators."""
    target: "capo_cloudwatchomni.types.target_config.TargetConfig"
    """The version of the experiment's target to run. Hosted runs support only agentCoreRuntime."""
    dataset: "capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset"
    """The dataset to run, with source AGENTCORE, an id and a published version. Fails with FIELD_REQUIRED without a version, and the version cannot be DRAFT. Omit caseCount and contentHash."""
    control: NotRequired["capo_cloudwatchomni.types.control_source.ControlSource"]
    """An optional control to compare the run with. A target control starts a second run on the same dataset alongside this one, which uses a second AgentCore batch evaluation and counts toward the experiment's run quota. Required by rules that use vsControl or paired metrics (RULE_CONTROL_REQUIRED)."""
    metadata: NotRequired["capo_cloudwatchomni.types.run_metadata_map.RunMetadataMap"]
    """Additional details about what the run tested, beyond the target and dataset versions."""
    description: NotRequired["capo_cloudwatchomni.types.description.Description"]
    """An optional description of the run, up to 1024 characters with no control characters. Cannot be changed after the run starts."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartExperimentRunInput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "rule" in value:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.serialize_cbor(
            value["rule"]
        )
    import capo_cloudwatchomni.types.experiment_evaluator_list

    out["evaluators"] = (
        capo_cloudwatchomni.types.experiment_evaluator_list.serialize_cbor(
            value["evaluators"]
        )
    )
    import capo_cloudwatchomni.types.target_config

    out["target"] = capo_cloudwatchomni.types.target_config.serialize_cbor(
        value["target"]
    )
    import capo_cloudwatchomni.types.experiment_run_dataset

    out["dataset"] = capo_cloudwatchomni.types.experiment_run_dataset.serialize_cbor(
        value["dataset"]
    )
    if "control" in value:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.serialize_cbor(
            value["control"]
        )
    if "metadata" in value:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.serialize_cbor(
            value["metadata"]
        )
    if "description" in value:
        out["description"] = value["description"]
    return out


def deserialize_cbor(data: dict) -> StartExperimentRunInput:
    out: StartExperimentRunInput = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("rule") is not None:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.deserialize_cbor(
            data["rule"]
        )
    if data.get("evaluators") is not None:
        import capo_cloudwatchomni.types.experiment_evaluator_list

        out["evaluators"] = (
            capo_cloudwatchomni.types.experiment_evaluator_list.deserialize_cbor(
                data["evaluators"]
            )
        )
    else:
        out["evaluators"] = []
    if data.get("target") is not None:
        import capo_cloudwatchomni.types.target_config

        out["target"] = capo_cloudwatchomni.types.target_config.deserialize_cbor(
            data["target"]
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("dataset") is not None:
        import capo_cloudwatchomni.types.experiment_run_dataset

        out["dataset"] = (
            capo_cloudwatchomni.types.experiment_run_dataset.deserialize_cbor(
                data["dataset"]
            )
        )
    else:
        raise DeserializationError("StartExperimentRunInput.dataset required")
    if data.get("control") is not None:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.deserialize_cbor(
            data["control"]
        )
    if data.get("metadata") is not None:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.deserialize_cbor(
            data["metadata"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out


def redact_sensitive(value: StartExperimentRunInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rule" in value:
        import capo_cloudwatchomni.types.experiment_rule

        out["rule"] = capo_cloudwatchomni.types.experiment_rule.redact_sensitive(
            value["rule"]
        )
    if "target" in value:
        import capo_cloudwatchomni.types.target_config

        out["target"] = capo_cloudwatchomni.types.target_config.redact_sensitive(
            value["target"]
        )
    if "control" in value:
        import capo_cloudwatchomni.types.control_source

        out["control"] = capo_cloudwatchomni.types.control_source.redact_sensitive(
            value["control"]
        )
    if "metadata" in value:
        import capo_cloudwatchomni.types.run_metadata_map

        out["metadata"] = capo_cloudwatchomni.types.run_metadata_map.redact_sensitive(
            value["metadata"]
        )
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
