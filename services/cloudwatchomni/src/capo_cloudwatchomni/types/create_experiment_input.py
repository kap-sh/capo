"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateExperimentInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.experiment_config
    import capo_cloudwatchomni.types.experiment_name
    import capo_cloudwatchomni.types.experiment_target
    import capo_cloudwatchomni.types.experiment_type
    import capo_cloudwatchomni.types.tag_map


class CreateExperimentInput(TypedDict, closed=True):
    client_token: NotRequired["capo_cloudwatchomni.types.client_token.ClientToken"]
    """Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a second experiment."""
    name: NotRequired["capo_cloudwatchomni.types.experiment_name.ExperimentName"]
    """The name of the experiment."""
    description: NotRequired["capo_cloudwatchomni.types.description.Description"]
    """An optional description of the experiment. Up to 1,024 characters, with no control characters."""
    target: "capo_cloudwatchomni.types.experiment_target.ExperimentTarget"
    """The target that the experiment tests, including its service name, environment, and definition. Cannot be changed after the experiment is created."""
    experiment_type: "capo_cloudwatchomni.types.experiment_type.ExperimentType"
    """The type of the experiment. Cannot be changed after the experiment is created."""
    experiment_config: "capo_cloudwatchomni.types.experiment_config.ExperimentConfig"
    """The configuration for the experiment's type. Its member must match experimentType: a DATASET experiment takes experimentConfig.dataset. The caller must have iam:PassRole on the execution role, the role must be assumable, and the results log group must exist and use the Standard log class."""
    tags: NotRequired["capo_cloudwatchomni.types.tag_map.TagMap"]
    """The tags to associate with the experiment. Tag keys that begin with the reserved `aws:` prefix are rejected with a ValidationException."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateExperimentInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_cloudwatchomni.types.experiment_target

    out["target"] = capo_cloudwatchomni.types.experiment_target._serialize_cbor(
        value["target"]
    )
    import capo_cloudwatchomni.types.experiment_type

    out["experimentType"] = capo_cloudwatchomni.types.experiment_type._serialize_cbor(
        value["experiment_type"]
    )
    import capo_cloudwatchomni.types.experiment_config

    out["experimentConfig"] = (
        capo_cloudwatchomni.types.experiment_config._serialize_cbor(
            value["experiment_config"]
        )
    )
    if "tags" in value:
        import capo_cloudwatchomni.types.tag_map

        out["tags"] = capo_cloudwatchomni.types.tag_map._serialize_cbor(value["tags"])
    return out


def _redact_sensitive(value: CreateExperimentInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
