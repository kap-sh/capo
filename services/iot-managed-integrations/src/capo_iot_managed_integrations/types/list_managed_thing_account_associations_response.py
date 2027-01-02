"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListManagedThingAccountAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.managed_thing_association_list


class ListManagedThingAccountAssociationsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_association_list.ManagedThingAssociationList"
    ]
    """<p>The list of managed thing associations that match the specified criteria, including the managed thing ID and account association ID for each association.</p>"""
    next_token: NotRequired["str"]
    """<p>A token used for pagination of results when there are more account associations than can be returned in a single response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListManagedThingAccountAssociationsResponse:
    out: ListManagedThingAccountAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_iot_managed_integrations.types.managed_thing_association_list

        out["items"] = (
            capo_iot_managed_integrations.types.managed_thing_association_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
