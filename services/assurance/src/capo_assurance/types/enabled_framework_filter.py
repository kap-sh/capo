"""Generated from Smithy shape ``com.amazonaws.assurance#EnabledFrameworkFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.enabled_framework_filter_name
    import capo_assurance.types.filter_value_list


class EnabledFrameworkFilter(TypedDict, closed=True):
    name: (
        "capo_assurance.types.enabled_framework_filter_name.EnabledFrameworkFilterName"
    )
    """<p>The enabled-framework attribute to match on.</p>"""
    values: "capo_assurance.types.filter_value_list.FilterValueList"
    """<p>The values to match the attribute against, compared for exact equality.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EnabledFrameworkFilter) -> dict:
    out: dict = {}
    import capo_assurance.types.enabled_framework_filter_name

    out["name"] = capo_assurance.types.enabled_framework_filter_name._serialize_cbor(
        value["name"]
    )
    import capo_assurance.types.filter_value_list

    out["values"] = capo_assurance.types.filter_value_list._serialize_cbor(
        value["values"]
    )
    return out
