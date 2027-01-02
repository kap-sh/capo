"""Generated from Smithy shape ``com.amazonaws.proton#DeleteRepositoryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.repository


class DeleteRepositoryOutput(TypedDict, closed=True):
    repository: NotRequired["capo_proton.types.repository.Repository"]
    """<p>The deleted repository link's detail data that's returned by Proton.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteRepositoryOutput:
    out: DeleteRepositoryOutput = {}  # type: ignore[typeddict-item]
    if data.get("repository") is not None:
        import capo_proton.types.repository

        out["repository"] = capo_proton.types.repository._deserialize_aws_json_1_0(
            data["repository"]
        )
    return out
