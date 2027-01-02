"""Generated from Smithy shape ``com.amazonaws.licensemanager#Filter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.filter_name
    import capo_license_manager.types.filter_values


class Filter(TypedDict, closed=True):
    name: NotRequired["capo_license_manager.types.filter_name.FilterName"]
    """<p>Name of the filter. Filter names are case-sensitive.</p>"""
    values: NotRequired["capo_license_manager.types.filter_values.FilterValues"]
    """<p>The value of the filter, which is case-sensitive. You can only specify one value for the filter.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Filter) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "values" in value:
        import capo_license_manager.types.filter_values

        out["Values"] = (
            capo_license_manager.types.filter_values._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out
