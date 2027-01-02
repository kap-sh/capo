"""Generated from Smithy shape ``com.amazonaws.deadline#AssumeFleetRoleForWorkerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_deadline.errors import DeserializationError

if TYPE_CHECKING:
    import capo_deadline.types.aws_credentials


class AssumeFleetRoleForWorkerResponse(TypedDict, closed=True):
    credentials: "capo_deadline.types.aws_credentials.AwsCredentials"
    """The credentials for the worker."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssumeFleetRoleForWorkerResponse:
    out: AssumeFleetRoleForWorkerResponse = {}  # type: ignore[typeddict-item]
    if data.get("credentials") is not None:
        import capo_deadline.types.aws_credentials

        out["credentials"] = capo_deadline.types.aws_credentials._deserialize_json(
            data["credentials"]
        )
    else:
        raise DeserializationError(
            "AssumeFleetRoleForWorkerResponse.credentials required"
        )
    return out
