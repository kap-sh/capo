"""Generated from Smithy shape ``com.amazonaws.proton#RejectEnvironmentAccountConnectionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.environment_account_connection


class RejectEnvironmentAccountConnectionOutput(TypedDict, closed=True):
    environment_account_connection: (
        "capo_proton.types.environment_account_connection.EnvironmentAccountConnection"
    )
    """<p>The environment connection account detail data that's returned by Proton.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RejectEnvironmentAccountConnectionOutput:
    out: RejectEnvironmentAccountConnectionOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentAccountConnection") is not None:
        import capo_proton.types.environment_account_connection

        out["environment_account_connection"] = (
            capo_proton.types.environment_account_connection._deserialize_aws_json_1_0(
                data["environmentAccountConnection"]
            )
        )
    else:
        raise DeserializationError(
            "RejectEnvironmentAccountConnectionOutput.environment_account_connection required"
        )
    return out
