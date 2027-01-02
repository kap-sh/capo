"""Generated from Smithy shape ``com.amazonaws.imagebuilder#FastLaunchConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.account_id
    import capo_imagebuilder.types.boolean
    import capo_imagebuilder.types.fast_launch_launch_template_specification
    import capo_imagebuilder.types.fast_launch_snapshot_configuration
    import capo_imagebuilder.types.max_parallel_launches


class FastLaunchConfiguration(TypedDict, closed=True):
    enabled: "capo_imagebuilder.types.boolean.Boolean"
    """<p>Specifies whether to enable Windows fast launch on the output AMI during distribution. A value of <code>false</code> means Image Builder takes no fast-launch action for this configuration.</p>"""
    snapshot_configuration: NotRequired[
        "capo_imagebuilder.types.fast_launch_snapshot_configuration.FastLaunchSnapshotConfiguration"
    ]
    """<p>Configuration settings for managing the number of snapshots that are created from pre-provisioned instances for the Windows AMI when Windows fast launch is enabled.</p>"""
    max_parallel_launches: NotRequired[
        "capo_imagebuilder.types.max_parallel_launches.MaxParallelLaunches"
    ]
    """<p>The maximum number of parallel instances that are launched for creating resources.</p>"""
    launch_template: NotRequired[
        "capo_imagebuilder.types.fast_launch_launch_template_specification.FastLaunchLaunchTemplateSpecification"
    ]
    """<p>The launch template that the fast-launch enabled Windows AMI uses when it launches Windows instances to create pre-provisioned snapshots.</p>"""
    account_id: NotRequired["capo_imagebuilder.types.account_id.AccountId"]
    """<p>The owner account ID for the fast-launch enabled Windows AMI.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FastLaunchConfiguration) -> dict:
    out: dict = {}
    out["enabled"] = value.get("enabled", False)
    if "snapshot_configuration" in value:
        import capo_imagebuilder.types.fast_launch_snapshot_configuration

        out["snapshotConfiguration"] = (
            capo_imagebuilder.types.fast_launch_snapshot_configuration._serialize_json(
                value["snapshot_configuration"]
            )
        )
    if "max_parallel_launches" in value:
        out["maxParallelLaunches"] = value["max_parallel_launches"]
    if "launch_template" in value:
        import capo_imagebuilder.types.fast_launch_launch_template_specification

        out["launchTemplate"] = (
            capo_imagebuilder.types.fast_launch_launch_template_specification._serialize_json(
                value["launch_template"]
            )
        )
    if "account_id" in value:
        out["accountId"] = value["account_id"]
    return out


def _deserialize_json(data: dict) -> FastLaunchConfiguration:
    out: FastLaunchConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("snapshotConfiguration") is not None:
        import capo_imagebuilder.types.fast_launch_snapshot_configuration

        out["snapshot_configuration"] = (
            capo_imagebuilder.types.fast_launch_snapshot_configuration._deserialize_json(
                data["snapshotConfiguration"]
            )
        )
    if data.get("maxParallelLaunches") is not None:
        out["max_parallel_launches"] = data["maxParallelLaunches"]
    if data.get("launchTemplate") is not None:
        import capo_imagebuilder.types.fast_launch_launch_template_specification

        out["launch_template"] = (
            capo_imagebuilder.types.fast_launch_launch_template_specification._deserialize_json(
                data["launchTemplate"]
            )
        )
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    return out
