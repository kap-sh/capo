"""Generated from Smithy shape ``com.amazonaws.fis#GetTargetAccountConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.target_account_configuration


class GetTargetAccountConfigurationResponse(TypedDict, closed=True):
    target_account_configuration: NotRequired[
        "capo_fis.types.target_account_configuration.TargetAccountConfiguration"
    ]
    """<p>Information about the target account configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTargetAccountConfigurationResponse:
    out: GetTargetAccountConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("targetAccountConfiguration") is not None:
        import capo_fis.types.target_account_configuration

        out["target_account_configuration"] = (
            capo_fis.types.target_account_configuration._deserialize_json(
                data["targetAccountConfiguration"]
            )
        )
    return out
