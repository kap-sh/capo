"""Generated from Smithy shape ``com.amazonaws.ivs#UpdateAdConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_ivs.errors import DeserializationError

if TYPE_CHECKING:
    import capo_ivs.types.ad_configuration


class UpdateAdConfigurationResponse(TypedDict, closed=True):
    ad_configuration: "capo_ivs.types.ad_configuration.AdConfiguration"
    """<p>Object specifying the updated ad configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAdConfigurationResponse:
    out: UpdateAdConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("adConfiguration") is not None:
        import capo_ivs.types.ad_configuration

        out["ad_configuration"] = capo_ivs.types.ad_configuration._deserialize_json(
            data["adConfiguration"]
        )
    else:
        raise DeserializationError(
            "UpdateAdConfigurationResponse.ad_configuration required"
        )
    return out
