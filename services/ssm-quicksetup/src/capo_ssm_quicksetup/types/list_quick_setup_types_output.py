"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ListQuickSetupTypesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.quick_setup_type_list


class ListQuickSetupTypesOutput(TypedDict, closed=True):
    quick_setup_type_list: NotRequired[
        "capo_ssm_quicksetup.types.quick_setup_type_list.QuickSetupTypeList"
    ]
    """<p>An array of Quick Setup types.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListQuickSetupTypesOutput:
    out: ListQuickSetupTypesOutput = {}  # type: ignore[typeddict-item]
    if data.get("QuickSetupTypeList") is not None:
        import capo_ssm_quicksetup.types.quick_setup_type_list

        out["quick_setup_type_list"] = (
            capo_ssm_quicksetup.types.quick_setup_type_list._deserialize_json(
                data["QuickSetupTypeList"]
            )
        )
    return out
