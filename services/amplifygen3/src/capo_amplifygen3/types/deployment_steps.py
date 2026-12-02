"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentSteps``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.build_step
    import capo_amplifygen3.types.deploy_step
    import capo_amplifygen3.types.migration_step


class DeploymentSteps(TypedDict, closed=True):
    build: NotRequired["capo_amplifygen3.types.build_step.BuildStep"]
    """<p>The build step.</p>"""
    migration: NotRequired["capo_amplifygen3.types.migration_step.MigrationStep"]
    """<p>The database migration step.</p>"""
    deploy: NotRequired["capo_amplifygen3.types.deploy_step.DeployStep"]
    """<p>The deploy step.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentSteps) -> dict:
    out: dict = {}
    if "build" in value:
        import capo_amplifygen3.types.build_step

        out["Build"] = capo_amplifygen3.types.build_step.serialize_json(value["build"])
    if "migration" in value:
        import capo_amplifygen3.types.migration_step

        out["Migration"] = capo_amplifygen3.types.migration_step.serialize_json(
            value["migration"]
        )
    if "deploy" in value:
        import capo_amplifygen3.types.deploy_step

        out["Deploy"] = capo_amplifygen3.types.deploy_step.serialize_json(
            value["deploy"]
        )
    return out


def deserialize_json(data: dict) -> DeploymentSteps:
    out: DeploymentSteps = {}  # type: ignore[typeddict-item]
    if data.get("Build") is not None:
        import capo_amplifygen3.types.build_step

        out["build"] = capo_amplifygen3.types.build_step.deserialize_json(data["Build"])
    if data.get("Migration") is not None:
        import capo_amplifygen3.types.migration_step

        out["migration"] = capo_amplifygen3.types.migration_step.deserialize_json(
            data["Migration"]
        )
    if data.get("Deploy") is not None:
        import capo_amplifygen3.types.deploy_step

        out["deploy"] = capo_amplifygen3.types.deploy_step.deserialize_json(
            data["Deploy"]
        )
    return out
