"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#DescribeEventBusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.bus_state
    import capo_eventbridgev2.types.description
    import capo_eventbridgev2.types.encryption_configuration
    import capo_eventbridgev2.types.event_bus_arn
    import capo_eventbridgev2.types.event_bus_name
    import capo_eventbridgev2.types.state_reason
    import capo_eventbridgev2.types.storage_configuration_output
    import capo_eventbridgev2.types.timestamp


class DescribeEventBusResponse(TypedDict, closed=True):
    event_bus_arn: NotRequired["capo_eventbridgev2.types.event_bus_arn.EventBusArn"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies an event bus.</p>"""
    name: NotRequired["capo_eventbridgev2.types.event_bus_name.EventBusName"]
    """<p>Name of an event bus. The first character must be alphanumeric; the remaining characters may also include '.', '-', and '_'. The grammar matches the name segment of EventBusArn (event-busv2/&lt;name&gt;/&lt;id&gt;), so every valid name can be represented in the bus's ARN. The same type is used everywhere a bus name appears.</p>"""
    description: NotRequired["capo_eventbridgev2.types.description.Description"]
    """<p>Free-text description. Used by every resource type that has one: event buses, subscribers, and event sources.</p>"""
    encryption_configuration: NotRequired[
        "capo_eventbridgev2.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>Encryption configuration for an event bus.</p>"""
    storage_configuration: NotRequired[
        "capo_eventbridgev2.types.storage_configuration_output.StorageConfigurationOutput"
    ]
    """<p>Event storage configuration of an event bus, as returned on reads.</p>"""
    creation_time: NotRequired["capo_eventbridgev2.types.timestamp.Timestamp"]
    """<p>The time the event bus was created.</p>"""
    last_modified_time: NotRequired["capo_eventbridgev2.types.timestamp.Timestamp"]
    """<p>The time the event bus was last modified.</p>"""
    state: NotRequired["capo_eventbridgev2.types.bus_state.BusState"]
    """<p>Lifecycle state of an event bus.</p> <ul> <li> <p>CREATING: Bus creation is in progress.</p> </li> <li> <p>CREATE_FAILED: Bus creation failed; see StateReason. The bus cannot be recovered or recreated in place: delete it with DeleteEventBus, then create a new bus.</p> </li> <li> <p>ACTIVE: Bus is fully operational and can accept events.</p> </li> <li> <p>UPDATING: Bus update is in progress.</p> </li> <li> <p>UPDATE_FAILED: Bus update failed; the bus remains operational with its previous configuration.</p> </li> <li> <p>DELETING: Bus deletion is actively in progress.</p> </li> <li> <p>DELETE_FAILED: Bus deletion failed; see StateReason. Retry DeleteEventBus after removing subscribers and event sources.</p> </li> </ul>"""
    state_reason: NotRequired["capo_eventbridgev2.types.state_reason.StateReason"]
    """<p>Human-readable explanation of why an event bus is in its current State. Omitted when the bus is in a normal operational state (ACTIVE). It stands in for the error response an asynchronous failure cannot return, so it applies only to resources with an asynchronous lifecycle: event buses. EventSources and subscribers are provisioned synchronously and report failures directly on the request.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DescribeEventBusResponse) -> dict:
    out: dict = {}
    if "event_bus_arn" in value:
        out["EventBusArn"] = value["event_bus_arn"]
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "encryption_configuration" in value:
        import capo_eventbridgev2.types.encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_eventbridgev2.types.encryption_configuration.serialize_cbor(
                value["encryption_configuration"]
            )
        )
    if "storage_configuration" in value:
        import capo_eventbridgev2.types.storage_configuration_output

        out["StorageConfiguration"] = (
            capo_eventbridgev2.types.storage_configuration_output.serialize_cbor(
                value["storage_configuration"]
            )
        )
    if "creation_time" in value:
        import capo_eventbridgev2.types.timestamp

        out["CreationTime"] = capo_eventbridgev2.types.timestamp.serialize_cbor(
            value["creation_time"]
        )
    if "last_modified_time" in value:
        import capo_eventbridgev2.types.timestamp

        out["LastModifiedTime"] = capo_eventbridgev2.types.timestamp.serialize_cbor(
            value["last_modified_time"]
        )
    if "state" in value:
        import capo_eventbridgev2.types.bus_state

        out["State"] = capo_eventbridgev2.types.bus_state.serialize_cbor(value["state"])
    if "state_reason" in value:
        out["StateReason"] = value["state_reason"]
    return out


def deserialize_cbor(data: dict) -> DescribeEventBusResponse:
    out: DescribeEventBusResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventBusArn") is not None:
        out["event_bus_arn"] = data["EventBusArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("EncryptionConfiguration") is not None:
        import capo_eventbridgev2.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_eventbridgev2.types.encryption_configuration.deserialize_cbor(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("StorageConfiguration") is not None:
        import capo_eventbridgev2.types.storage_configuration_output

        out["storage_configuration"] = (
            capo_eventbridgev2.types.storage_configuration_output.deserialize_cbor(
                data["StorageConfiguration"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_eventbridgev2.types.timestamp

        out["creation_time"] = capo_eventbridgev2.types.timestamp.deserialize_cbor(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_eventbridgev2.types.timestamp

        out["last_modified_time"] = capo_eventbridgev2.types.timestamp.deserialize_cbor(
            data["LastModifiedTime"]
        )
    if data.get("State") is not None:
        import capo_eventbridgev2.types.bus_state

        out["state"] = capo_eventbridgev2.types.bus_state.deserialize_cbor(
            data["State"]
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    return out
