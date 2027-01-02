"""Generated from Smithy shape ``com.amazonaws.backup#GetTieringConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.tiering_configuration


class GetTieringConfigurationOutput(TypedDict, closed=True):
    tiering_configuration: NotRequired[
        "capo_backup.types.tiering_configuration.TieringConfiguration"
    ]
    """<p>Specifies the body of a tiering configuration. Includes <code>TieringConfigurationName</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTieringConfigurationOutput:
    out: GetTieringConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("TieringConfiguration") is not None:
        import capo_backup.types.tiering_configuration

        out["tiering_configuration"] = (
            capo_backup.types.tiering_configuration._deserialize_json(
                data["TieringConfiguration"]
            )
        )
    return out
