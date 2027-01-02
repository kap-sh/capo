"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship_filter_name
    import capo_fsx.types.snapmirror_relationship_filter_values


class SnapmirrorRelationshipFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_fsx.types.snapmirror_relationship_filter_name.SnapmirrorRelationshipFilterName"
    ]
    """<p>The name for this filter.</p>"""
    values: NotRequired[
        "capo_fsx.types.snapmirror_relationship_filter_values.SnapmirrorRelationshipFilterValues"
    ]
    """<p>The values of the filter. These are all the values for any of the applied filters.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorRelationshipFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_fsx.types.snapmirror_relationship_filter_name

        out["Name"] = (
            capo_fsx.types.snapmirror_relationship_filter_name._serialize_aws_json_1_1(
                value["name"]
            )
        )
    if "values" in value:
        import capo_fsx.types.snapmirror_relationship_filter_values

        out["Values"] = (
            capo_fsx.types.snapmirror_relationship_filter_values._serialize_aws_json_1_1(
                value["values"]
            )
        )
    return out
