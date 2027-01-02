"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ListManagedThingSchemasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.managed_thing_schema_list_definition
    import capo_iot_managed_integrations.types.next_token


class ListManagedThingSchemasResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_schema_list_definition.ManagedThingSchemaListDefinition"
    ]
    """<p>The list of managed thing schemas.</p>"""
    next_token: NotRequired["capo_iot_managed_integrations.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListManagedThingSchemasResponse:
    out: ListManagedThingSchemasResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_iot_managed_integrations.types.managed_thing_schema_list_definition

        out["items"] = (
            capo_iot_managed_integrations.types.managed_thing_schema_list_definition._deserialize_json(
                data["Items"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
