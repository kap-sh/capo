"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickAuthenticationConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.quick_authentication_configuration_detail_input
    import capo_quicksight.types.quick_authentication_type


class QuickAuthenticationConfigInput(TypedDict, closed=True):
    quick_authentication_type: (
        "capo_quicksight.types.quick_authentication_type.QuickAuthenticationType"
    )
    """<p>How the external client authenticates to Quick Sight.</p>"""
    quick_authentication_configuration_detail_input: NotRequired[
        "capo_quicksight.types.quick_authentication_configuration_detail_input.QuickAuthenticationConfigurationDetailInput"
    ]
    """<p>The details of the Quick Sight authentication configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QuickAuthenticationConfigInput) -> dict:
    out: dict = {}
    import capo_quicksight.types.quick_authentication_type

    out["QuickAuthenticationType"] = (
        capo_quicksight.types.quick_authentication_type._serialize_json(
            value["quick_authentication_type"]
        )
    )
    if "quick_authentication_configuration_detail_input" in value:
        import capo_quicksight.types.quick_authentication_configuration_detail_input

        out["QuickAuthenticationConfigurationDetailInput"] = (
            capo_quicksight.types.quick_authentication_configuration_detail_input._serialize_json(
                value["quick_authentication_configuration_detail_input"]
            )
        )
    return out
