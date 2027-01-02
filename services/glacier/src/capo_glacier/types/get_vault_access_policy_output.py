"""Generated from Smithy shape ``com.amazonaws.glacier#GetVaultAccessPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.vault_access_policy


class GetVaultAccessPolicyOutput(TypedDict, closed=True):
    policy: NotRequired["capo_glacier.types.vault_access_policy.VaultAccessPolicy"]
    """<p>Contains the returned vault access policy as a JSON string.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVaultAccessPolicyOutput:
    out: GetVaultAccessPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        import capo_glacier.types.vault_access_policy

        out["policy"] = capo_glacier.types.vault_access_policy._deserialize_json(
            data["policy"]
        )
    return out
