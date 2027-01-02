"""Generated from Smithy shape ``com.amazonaws.mwaa#CreateEnvironmentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.environment_arn


class CreateEnvironmentOutput(TypedDict, closed=True):
    arn: NotRequired["capo_mwaa.types.environment_arn.EnvironmentArn"]
    """<p>The Amazon Resource Name (ARN) returned in the response for the environment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateEnvironmentOutput:
    out: CreateEnvironmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
