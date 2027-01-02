"""Generated from Smithy shape ``com.amazonaws.licensemanagerlinuxsubscriptions#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_linux_subscriptions.types.operator
    import capo_license_manager_linux_subscriptions.types.string_list


class Filter(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The type of name to filter by.</p>"""
    values: NotRequired[
        "capo_license_manager_linux_subscriptions.types.string_list.StringList"
    ]
    """<p>One or more values for the name to filter by.</p>"""
    operator: NotRequired[
        "capo_license_manager_linux_subscriptions.types.operator.Operator"
    ]
    """<p>An operator for filtering results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Filter) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "values" in value:
        import capo_license_manager_linux_subscriptions.types.string_list

        out["Values"] = (
            capo_license_manager_linux_subscriptions.types.string_list._serialize_json(
                value["values"]
            )
        )
    if "operator" in value:
        out["Operator"] = value["operator"]
    return out
