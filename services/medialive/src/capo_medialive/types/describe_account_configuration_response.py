"""Generated from Smithy shape ``com.amazonaws.medialive#DescribeAccountConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.account_configuration


class DescribeAccountConfigurationResponse(TypedDict, closed=True):
    account_configuration: NotRequired[
        "capo_medialive.types.account_configuration.AccountConfiguration"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAccountConfigurationResponse:
    out: DescribeAccountConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("accountConfiguration") is not None:
        import capo_medialive.types.account_configuration

        out["account_configuration"] = (
            capo_medialive.types.account_configuration._deserialize_json(
                data["accountConfiguration"]
            )
        )
    return out
