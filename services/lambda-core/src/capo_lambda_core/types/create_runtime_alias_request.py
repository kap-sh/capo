"""Generated from Smithy shape ``com.amazonaws.lambdacore#CreateRuntimeAliasRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda_core.types.runtime_alias_description
    import capo_lambda_core.types.runtime_alias_name
    import capo_lambda_core.types.runtime_identifier
    import capo_lambda_core.types.runtime_release_lifecycle
    import capo_lambda_core.types.runtime_version_name


class CreateRuntimeAliasRequest(TypedDict, closed=True):
    runtime_name: "capo_lambda_core.types.runtime_identifier.RuntimeIdentifier"
    """The name or ARN of the runtime to create an alias for."""
    runtime_version: "capo_lambda_core.types.runtime_version_name.RuntimeVersionName"
    """The name of the runtime version the alias points to."""
    name: "capo_lambda_core.types.runtime_alias_name.RuntimeAliasName"
    """The name to assign to the new runtime alias."""
    description: NotRequired[
        "capo_lambda_core.types.runtime_alias_description.RuntimeAliasDescription"
    ]
    """A description of the runtime alias."""
    release_lifecycle: NotRequired[
        "capo_lambda_core.types.runtime_release_lifecycle.RuntimeReleaseLifecycle"
    ]
    """The runtime lifecycle for the alias. By default, this is inherited from the runtime lifecycle. Optionally, you can override the lifecycle information at the alias level, if required."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateRuntimeAliasRequest) -> dict:
    out: dict = {}
    out["RuntimeVersion"] = value["runtime_version"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "release_lifecycle" in value:
        import capo_lambda_core.types.runtime_release_lifecycle

        out["ReleaseLifecycle"] = (
            capo_lambda_core.types.runtime_release_lifecycle._serialize_json(
                value["release_lifecycle"]
            )
        )
    return out
