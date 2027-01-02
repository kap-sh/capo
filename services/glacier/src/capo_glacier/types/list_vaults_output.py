"""Generated from Smithy shape ``com.amazonaws.glacier#ListVaultsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.string
    import capo_glacier.types.vault_list


class ListVaultsOutput(TypedDict, closed=True):
    vault_list: NotRequired["capo_glacier.types.vault_list.VaultList"]
    """<p>List of vaults.</p>"""
    marker: NotRequired["capo_glacier.types.string.string"]
    """<p>The vault ARN at which to continue pagination of the results. You use the marker in another List Vaults request to obtain more vaults in the list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVaultsOutput:
    out: ListVaultsOutput = {}  # type: ignore[typeddict-item]
    if data.get("VaultList") is not None:
        import capo_glacier.types.vault_list

        out["vault_list"] = capo_glacier.types.vault_list._deserialize_json(
            data["VaultList"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
