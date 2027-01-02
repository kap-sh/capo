"""Generated from Smithy shape ``com.amazonaws.migrationhubrefactorspaces#LambdaEndpointSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub_refactor_spaces.types.lambda_arn


class LambdaEndpointSummary(TypedDict, closed=True):
    arn: NotRequired["capo_migration_hub_refactor_spaces.types.lambda_arn.LambdaArn"]
    """<p>The Amazon Resource Name (ARN) of the Lambda endpoint. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LambdaEndpointSummary:
    out: LambdaEndpointSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
