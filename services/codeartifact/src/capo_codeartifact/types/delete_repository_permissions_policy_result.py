"""Generated from Smithy shape ``com.amazonaws.codeartifact#DeleteRepositoryPermissionsPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.resource_policy


class DeleteRepositoryPermissionsPolicyResult(TypedDict, closed=True):
    policy: NotRequired["capo_codeartifact.types.resource_policy.ResourcePolicy"]
    """<p> Information about the deleted policy after processing the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteRepositoryPermissionsPolicyResult:
    out: DeleteRepositoryPermissionsPolicyResult = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        import capo_codeartifact.types.resource_policy

        out["policy"] = capo_codeartifact.types.resource_policy._deserialize_json(
            data["policy"]
        )
    return out
