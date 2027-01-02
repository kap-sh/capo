"""Generated from Smithy shape ``com.amazonaws.quicksight#QuickAuthenticationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.quick_authentication_configuration_detail
    import capo_quicksight.types.quick_authentication_type


class QuickAuthenticationConfig(TypedDict, closed=True):
    quick_authentication_type: (
        "capo_quicksight.types.quick_authentication_type.QuickAuthenticationType"
    )
    """<p>How the external client authenticates to Quick Sight.</p>"""
    quick_authentication_configuration_detail: NotRequired[
        "capo_quicksight.types.quick_authentication_configuration_detail.QuickAuthenticationConfigurationDetail"
    ]
    """<p>The details of the Quick Sight authentication configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> QuickAuthenticationConfig:
    out: QuickAuthenticationConfig = {}  # type: ignore[typeddict-item]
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
    if data.get("QuickAuthenticationConfigurationDetail") is not None:
        import capo_quicksight.types.quick_authentication_configuration_detail

        out["quick_authentication_configuration_detail"] = (
            capo_quicksight.types.quick_authentication_configuration_detail._deserialize_json(
                data["QuickAuthenticationConfigurationDetail"]
            )
        )
    return out
