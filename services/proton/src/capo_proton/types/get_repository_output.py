"""Generated from Smithy shape ``com.amazonaws.proton#GetRepositoryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.repository


class GetRepositoryOutput(TypedDict, closed=True):
    repository: "capo_proton.types.repository.Repository"
    """<p>The repository link's detail data that's returned by Proton.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetRepositoryOutput:
    out: GetRepositoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("repository") is not None:
        import capo_proton.types.repository

        out["repository"] = capo_proton.types.repository._deserialize_aws_json_1_0(
            data["repository"]
        )
    else:
        raise DeserializationError("GetRepositoryOutput.repository required")
    return out
