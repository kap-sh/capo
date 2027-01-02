"""Generated from Smithy shape ``com.amazonaws.proton#DeleteEnvironmentAccountConnectionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.environment_account_connection


class DeleteEnvironmentAccountConnectionOutput(TypedDict, closed=True):
    environment_account_connection: NotRequired[
        "capo_proton.types.environment_account_connection.EnvironmentAccountConnection"
    ]
    """<p>The detailed data of the environment account connection being deleted.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteEnvironmentAccountConnectionOutput:
    out: DeleteEnvironmentAccountConnectionOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentAccountConnection") is not None:
        import capo_proton.types.environment_account_connection

        out["environment_account_connection"] = (
            capo_proton.types.environment_account_connection._deserialize_aws_json_1_0(
                data["environmentAccountConnection"]
            )
        )
    return out
