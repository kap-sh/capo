"""Generated from Smithy shape ``com.amazonaws.mwaa#UpdateEnvironmentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.environment_arn


class UpdateEnvironmentOutput(TypedDict, closed=True):
    arn: NotRequired["capo_mwaa.types.environment_arn.EnvironmentArn"]
    """<p>The Amazon Resource Name (ARN) of the Amazon MWAA environment. For example, <code>arn:aws:airflow:us-east-1:123456789012:environment/MyMWAAEnvironment</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateEnvironmentOutput:
    out: UpdateEnvironmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
