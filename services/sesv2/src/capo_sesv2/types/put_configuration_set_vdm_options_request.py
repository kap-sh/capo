"""Generated from Smithy shape ``com.amazonaws.sesv2#PutConfigurationSetVdmOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.configuration_set_name
    import capo_sesv2.types.vdm_options


class PutConfigurationSetVdmOptionsRequest(TypedDict, closed=True):
    configuration_set_name: (
        "capo_sesv2.types.configuration_set_name.ConfigurationSetName"
    )
    """<p>The name of the configuration set.</p>"""
    vdm_options: NotRequired["capo_sesv2.types.vdm_options.VdmOptions"]
    """<p>The VDM options to apply to the configuration set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutConfigurationSetVdmOptionsRequest) -> dict:
    out: dict = {}
    if "vdm_options" in value:
        import capo_sesv2.types.vdm_options

        out["VdmOptions"] = capo_sesv2.types.vdm_options._serialize_json(
            value["vdm_options"]
        )
    return out
