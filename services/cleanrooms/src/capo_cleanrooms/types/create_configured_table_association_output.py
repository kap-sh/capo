"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CreateConfiguredTableAssociationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cleanrooms.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_table_association


class CreateConfiguredTableAssociationOutput(TypedDict, closed=True):
    configured_table_association: (
        "capo_cleanrooms.types.configured_table_association.ConfiguredTableAssociation"
    )
    """<p>The configured table association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConfiguredTableAssociationOutput:
    out: CreateConfiguredTableAssociationOutput = {}  # type: ignore[typeddict-item]
    if data.get("configuredTableAssociation") is not None:
        import capo_cleanrooms.types.configured_table_association

        out["configured_table_association"] = (
            capo_cleanrooms.types.configured_table_association._deserialize_json(
                data["configuredTableAssociation"]
            )
        )
    else:
        raise DeserializationError(
            "CreateConfiguredTableAssociationOutput.configured_table_association required"
        )
    return out
