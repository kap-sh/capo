"""Generated from Smithy shape ``com.amazonaws.ivs#GetAdConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.ad_configuration


class GetAdConfigurationResponse(TypedDict, closed=True):
    ad_configuration: NotRequired["capo_ivs.types.ad_configuration.AdConfiguration"]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAdConfigurationResponse:
    out: GetAdConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("adConfiguration") is not None:
        import capo_ivs.types.ad_configuration

        out["ad_configuration"] = capo_ivs.types.ad_configuration._deserialize_json(
            data["adConfiguration"]
        )
    return out
