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
def serialize_json(value: QuickAuthenticationConfigInput) -> dict:
    out: dict = {}
    import capo_quicksight.types.quick_authentication_type

    out["QuickAuthenticationType"] = (
        capo_quicksight.types.quick_authentication_type.serialize_json(
            value["quick_authentication_type"]
        )
    )
    if "quick_authentication_configuration_detail_input" in value:
        import capo_quicksight.types.quick_authentication_configuration_detail_input

        out["QuickAuthenticationConfigurationDetailInput"] = (
            capo_quicksight.types.quick_authentication_configuration_detail_input.serialize_json(
                value["quick_authentication_configuration_detail_input"]
            )
        )
    return out


def deserialize_json(data: dict) -> QuickAuthenticationConfigInput:
    out: QuickAuthenticationConfigInput = {}  # type: ignore[typeddict-item]
    if data.get("QuickAuthenticationType") is not None:
        import capo_quicksight.types.quick_authentication_type

        out["quick_authentication_type"] = (
            capo_quicksight.types.quick_authentication_type.deserialize_json(
                data["QuickAuthenticationType"]
            )
        )
    else:
        import typing

        out["quick_authentication_type"] = typing.cast(
            "capo_quicksight.types.quick_authentication_type.QuickAuthenticationType",
            "",
        )
    if data.get("QuickAuthenticationConfigurationDetailInput") is not None:
        import capo_quicksight.types.quick_authentication_configuration_detail_input

        out["quick_authentication_configuration_detail_input"] = (
            capo_quicksight.types.quick_authentication_configuration_detail_input.deserialize_json(
                data["QuickAuthenticationConfigurationDetailInput"]
            )
        )
    return out
