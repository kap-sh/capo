"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickAuthenticationConfigCreateOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.quick_authentication_configuration_detail_create_output
    import capo_quicksight.types.quick_authentication_type


class QuickAuthenticationConfigCreateOutput(TypedDict, closed=True):
    quick_authentication_type: (
        "capo_quicksight.types.quick_authentication_type.QuickAuthenticationType"
    )
    """<p>How the external client authenticates to Quick Sight.</p>"""
    quick_authentication_configuration_detail_create_output: NotRequired[
        "capo_quicksight.types.quick_authentication_configuration_detail_create_output.QuickAuthenticationConfigurationDetailCreateOutput"
    ]
    """<p>The details of the Quick Sight authentication configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuickAuthenticationConfigCreateOutput:
    out: QuickAuthenticationConfigCreateOutput = {}  # type: ignore[typeddict-item]
    if data.get("QuickAuthenticationType") is not None:
        import capo_quicksight.types.quick_authentication_type

        out["quick_authentication_type"] = (
            capo_quicksight.types.quick_authentication_type._deserialize_json(
                data["QuickAuthenticationType"]
            )
        )
    else:
        import typing

        out["quick_authentication_type"] = typing.cast(
            "capo_quicksight.types.quick_authentication_type.QuickAuthenticationType",
            "",
        )
    if data.get("QuickAuthenticationConfigurationDetailCreateOutput") is not None:
        import capo_quicksight.types.quick_authentication_configuration_detail_create_output

        out["quick_authentication_configuration_detail_create_output"] = (
            capo_quicksight.types.quick_authentication_configuration_detail_create_output._deserialize_json(
                data["QuickAuthenticationConfigurationDetailCreateOutput"]
            )
        )
    return out
