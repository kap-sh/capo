"""Generated from Smithy shape ``com.amazonaws.workmail#ListResourcesFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.entity_state
    import capo_workmail.types.string


class ListResourcesFilters(TypedDict, closed=True):
    name_prefix: NotRequired["capo_workmail.types.string.String"]
    """<p>Filters only resource that start with the entered name prefix .</p>"""
    primary_email_prefix: NotRequired["capo_workmail.types.string.String"]
    """<p>Filters only resource with the provided primary email prefix.</p>"""
    state: NotRequired["capo_workmail.types.entity_state.EntityState"]
    """<p>Filters only resource with the provided state.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListResourcesFilters) -> dict:
    out: dict = {}
    if "name_prefix" in value:
        out["NamePrefix"] = value["name_prefix"]
    if "primary_email_prefix" in value:
        out["PrimaryEmailPrefix"] = value["primary_email_prefix"]
    if "state" in value:
        import capo_workmail.types.entity_state

        out["State"] = capo_workmail.types.entity_state._serialize_aws_json_1_1(
            value["state"]
        )
    return out
