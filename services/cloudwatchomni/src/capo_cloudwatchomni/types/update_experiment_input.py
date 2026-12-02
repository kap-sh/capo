"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#UpdateExperimentInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.experiment_config
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_name
    import capo_cloudwatchomni.types.experiment_run_id_or_empty


class UpdateExperimentInput(TypedDict, closed=True):
    experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId"
    """The ID of the experiment to update."""
    name: NotRequired["capo_cloudwatchomni.types.experiment_name.ExperimentName"]
    """A new name for the experiment. Omit to leave unchanged."""
    description: NotRequired["capo_cloudwatchomni.types.description.Description"]
    """A new description of the experiment. Omit to leave unchanged; an empty string clears it."""
    experiment_config: NotRequired[
        "capo_cloudwatchomni.types.experiment_config.ExperimentConfig"
    ]
    """A new configuration for the experiment. Omit to leave unchanged. Replaces the configuration in full, and its member must match the experiment's type: a DATASET experiment takes only experimentConfig.dataset. The configuration is validated as in CreateExperiment: a new execution role requires iam:PassRole, the role must be assumable, and the results log group must exist and use the Standard log class. Applies to runs started after the update."""
    baseline_run_id: NotRequired[
        "capo_cloudwatchomni.types.experiment_run_id_or_empty.ExperimentRunIdOrEmpty"
    ]
    """The ID of the run to make the experiment's baseline. Omit to leave unchanged; an empty string clears it. The run must be a COMPLETED target run of this experiment. A live control's run is rejected whether or not it has ended, but a run used as another run's historical control is a target run and is accepted. Otherwise fails with a ValidationException. Deleting the baseline run clears the baseline."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateExperimentInput) -> dict:
    out: dict = {}
    out["experimentId"] = value["experiment_id"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "experiment_config" in value:
        import capo_cloudwatchomni.types.experiment_config

        out["experimentConfig"] = (
            capo_cloudwatchomni.types.experiment_config.serialize_cbor(
                value["experiment_config"]
            )
        )
    if "baseline_run_id" in value:
        out["baselineRunId"] = value["baseline_run_id"]
    return out


def deserialize_cbor(data: dict) -> UpdateExperimentInput:
    out: UpdateExperimentInput = {}  # type: ignore[typeddict-item]
    if data.get("experimentId") is not None:
        out["experiment_id"] = data["experimentId"]
    else:
        out["experiment_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("experimentConfig") is not None:
        import capo_cloudwatchomni.types.experiment_config

        out["experiment_config"] = (
            capo_cloudwatchomni.types.experiment_config.deserialize_cbor(
                data["experimentConfig"]
            )
        )
    if data.get("baselineRunId") is not None:
        out["baseline_run_id"] = data["baselineRunId"]
    return out


def redact_sensitive(value: UpdateExperimentInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
