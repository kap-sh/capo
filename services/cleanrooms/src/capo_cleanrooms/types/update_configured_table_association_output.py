"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateConfiguredTableAssociationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_association


class UpdateConfiguredTableAssociationOutput(TypedDict, closed=True):
    configured_table_association: (
        "capo_cleanrooms.types.configured_table_association.ConfiguredTableAssociation"
    )
    """<p>The entire updated configured table association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateConfiguredTableAssociationOutput:
    out: UpdateConfiguredTableAssociationOutput = {}  # type: ignore[typeddict-item]
    if data.get("configuredTableAssociation") is not None:
        import capo_cleanrooms.types.configured_table_association

        out["configured_table_association"] = (
            capo_cleanrooms.types.configured_table_association._deserialize_json(
                data["configuredTableAssociation"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateConfiguredTableAssociationOutput.configured_table_association required"
        )
    return out
