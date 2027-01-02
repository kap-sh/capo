"""Generated from Smithy shape ``com.amazonaws.configservice#ExecutionControls``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.ssm_controls


class ExecutionControls(TypedDict, closed=True):
    ssm_controls: NotRequired["capo_config_service.types.ssm_controls.SsmControls"]
    """<p>A SsmControls object.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExecutionControls) -> dict:
    out: dict = {}
    if "ssm_controls" in value:
        import capo_config_service.types.ssm_controls

        out["SsmControls"] = (
            capo_config_service.types.ssm_controls._serialize_aws_json_1_1(
                value["ssm_controls"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ExecutionControls:
    out: ExecutionControls = {}  # type: ignore[typeddict-item]
    if data.get("SsmControls") is not None:
        import capo_config_service.types.ssm_controls

        out["ssm_controls"] = (
            capo_config_service.types.ssm_controls._deserialize_aws_json_1_1(
                data["SsmControls"]
            )
        )
    return out
