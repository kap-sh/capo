"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#GetMicrovmImageBuildOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_lambda_microvms.types.architecture
    import capo_lambda_microvms.types.build_state
    import capo_lambda_microvms.types.chipset
    import capo_lambda_microvms.types.non_blank_string
    import capo_lambda_microvms.types.snapshot_build


class GetMicrovmImageBuildOutput(TypedDict, closed=True):
    image_arn: "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    """<p>The ARN of the MicroVM image.</p>"""
    image_version: "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    """<p>The version of the MicroVM image.</p>"""
    build_id: "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    """<p>The build request ID.</p>"""
    build_state: "capo_lambda_microvms.types.build_state.BuildState"
    """<p>The current state of the build.</p>"""
    architecture: "capo_lambda_microvms.types.architecture.Architecture"
    """<p>The target CPU architecture for the build. Supported value: ARM_64.</p>"""
    chipset: "capo_lambda_microvms.types.chipset.Chipset"
    """<p>The target chipset for the build.</p>"""
    chipset_generation: "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    """<p>The target chipset generation for the build.</p>"""
    state_reason: NotRequired["str"]
    """<p>The reason for the build state, if applicable.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the build was created.</p>"""
    snapshot_build: NotRequired[
        "capo_lambda_microvms.types.snapshot_build.SnapshotBuild"
    ]
    """<p>The snapshot build details, including memory and disk snapshot sizes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMicrovmImageBuildOutput:
    out: GetMicrovmImageBuildOutput = {}  # type: ignore[typeddict-item]
    if data.get("imageArn") is not None:
        out["image_arn"] = data["imageArn"]
    else:
        out["image_arn"] = ""
    if data.get("imageVersion") is not None:
        out["image_version"] = data["imageVersion"]
    else:
        out["image_version"] = ""
    if data.get("buildId") is not None:
        out["build_id"] = data["buildId"]
    else:
        out["build_id"] = ""
    if data.get("buildState") is not None:
        import capo_lambda_microvms.types.build_state

        out["build_state"] = capo_lambda_microvms.types.build_state._deserialize_json(
            data["buildState"]
        )
    else:
        import typing

        out["build_state"] = typing.cast(
            "capo_lambda_microvms.types.build_state.BuildState", ""
        )
    if data.get("architecture") is not None:
        import capo_lambda_microvms.types.architecture

        out["architecture"] = capo_lambda_microvms.types.architecture._deserialize_json(
            data["architecture"]
        )
    else:
        import typing

        out["architecture"] = typing.cast(
            "capo_lambda_microvms.types.architecture.Architecture", ""
        )
    if data.get("chipset") is not None:
        import capo_lambda_microvms.types.chipset

        out["chipset"] = capo_lambda_microvms.types.chipset._deserialize_json(
            data["chipset"]
        )
    else:
        import typing

        out["chipset"] = typing.cast("capo_lambda_microvms.types.chipset.Chipset", "")
    if data.get("chipsetGeneration") is not None:
        out["chipset_generation"] = data["chipsetGeneration"]
    else:
        out["chipset_generation"] = ""
    if data.get("stateReason") is not None:
        out["state_reason"] = data["stateReason"]
    if data.get("createdAt") is not None:
        import capo_lambda_microvms.types._prelude.timestamp

        out["created_at"] = (
            capo_lambda_microvms.types._prelude.timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("snapshotBuild") is not None:
        import capo_lambda_microvms.types.snapshot_build

        out["snapshot_build"] = (
            capo_lambda_microvms.types.snapshot_build._deserialize_json(
                data["snapshotBuild"]
            )
        )
    return out
