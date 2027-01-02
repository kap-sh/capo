"""Generated from Smithy shape ``com.amazonaws.backup#RecoveryPointSelection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.date_range
    import capo_backup.types.resource_identifiers
    import capo_backup.types.vault_names


class RecoveryPointSelection(TypedDict, closed=True):
    vault_names: NotRequired["capo_backup.types.vault_names.VaultNames"]
    """<p>These are the names of the vaults in which the selected recovery points are contained.</p>"""
    resource_identifiers: NotRequired[
        "capo_backup.types.resource_identifiers.ResourceIdentifiers"
    ]
    """<p>These are the resources included in the resource selection (including type of resources and vaults).</p>"""
    date_range: NotRequired["capo_backup.types.date_range.DateRange"]


# --- restJson1 ser/de ---
def _serialize_json(value: RecoveryPointSelection) -> dict:
    out: dict = {}
    if "vault_names" in value:
        import capo_backup.types.vault_names

        out["VaultNames"] = capo_backup.types.vault_names._serialize_json(
            value["vault_names"]
        )
    if "resource_identifiers" in value:
        import capo_backup.types.resource_identifiers

        out["ResourceIdentifiers"] = (
            capo_backup.types.resource_identifiers._serialize_json(
                value["resource_identifiers"]
            )
        )
    if "date_range" in value:
        import capo_backup.types.date_range

        out["DateRange"] = capo_backup.types.date_range._serialize_json(
            value["date_range"]
        )
    return out


def _deserialize_json(data: dict) -> RecoveryPointSelection:
    out: RecoveryPointSelection = {}  # type: ignore[typeddict-item]
    if data.get("VaultNames") is not None:
        import capo_backup.types.vault_names

        out["vault_names"] = capo_backup.types.vault_names._deserialize_json(
            data["VaultNames"]
        )
    if data.get("ResourceIdentifiers") is not None:
        import capo_backup.types.resource_identifiers

        out["resource_identifiers"] = (
            capo_backup.types.resource_identifiers._deserialize_json(
                data["ResourceIdentifiers"]
            )
        )
    if data.get("DateRange") is not None:
        import capo_backup.types.date_range

        out["date_range"] = capo_backup.types.date_range._deserialize_json(
            data["DateRange"]
        )
    return out
