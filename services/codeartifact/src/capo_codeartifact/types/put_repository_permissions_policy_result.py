"""Generated from Smithy shape ``com.amazonaws.codeartifact#PutRepositoryPermissionsPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeartifact.types.resource_policy


class PutRepositoryPermissionsPolicyResult(TypedDict, closed=True):
    policy: NotRequired["capo_codeartifact.types.resource_policy.ResourcePolicy"]
    """<p> The resource policy that was set after processing the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutRepositoryPermissionsPolicyResult:
    out: PutRepositoryPermissionsPolicyResult = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        import capo_codeartifact.types.resource_policy

        out["policy"] = capo_codeartifact.types.resource_policy._deserialize_json(
            data["policy"]
        )
    return out
