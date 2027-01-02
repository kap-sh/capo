"""Generated from Smithy shape ``com.amazonaws.iot#DescribeThingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.attributes
    import capo_iot.types.billing_group_name
    import capo_iot.types.client_id
    import capo_iot.types.thing_arn
    import capo_iot.types.thing_id
    import capo_iot.types.thing_name
    import capo_iot.types.thing_type_name
    import capo_iot.types.version


class DescribeThingResponse(TypedDict, closed=True):
    default_client_id: NotRequired["capo_iot.types.client_id.ClientId"]
    """<p>The default MQTT client ID. For a typical device, the thing name is also used as the default MQTT client ID. Although we don’t require a mapping between a thing's registry name and its use of MQTT client IDs, certificates, or shadow state, we recommend that you choose a thing name and use it as the MQTT client ID for the registry and the Device Shadow service.</p> <p>This lets you better organize your IoT fleet without removing the flexibility of the underlying device certificate model or shadows.</p>"""
    thing_name: NotRequired["capo_iot.types.thing_name.ThingName"]
    """<p>The name of the thing.</p>"""
    thing_id: NotRequired["capo_iot.types.thing_id.ThingId"]
    """<p>The ID of the thing to describe.</p>"""
    thing_arn: NotRequired["capo_iot.types.thing_arn.ThingArn"]
    """<p>The ARN of the thing to describe.</p>"""
    thing_type_name: NotRequired["capo_iot.types.thing_type_name.ThingTypeName"]
    """<p>The thing type name.</p>"""
    attributes: NotRequired["capo_iot.types.attributes.Attributes"]
    """<p>The thing attributes.</p>"""
    version: "capo_iot.types.version.Version"
    """<p>The current version of the thing record in the registry.</p> <note> <p>To avoid unintentional changes to the information in the registry, you can pass the version information in the <code>expectedVersion</code> parameter of the <code>UpdateThing</code> and <code>DeleteThing</code> calls.</p> </note>"""
    billing_group_name: NotRequired[
        "capo_iot.types.billing_group_name.BillingGroupName"
    ]
    """<p>The name of the billing group the thing belongs to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeThingResponse:
    out: DescribeThingResponse = {}  # type: ignore[typeddict-item]
    if data.get("defaultClientId") is not None:
        out["default_client_id"] = data["defaultClientId"]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    if data.get("thingId") is not None:
        out["thing_id"] = data["thingId"]
    if data.get("thingArn") is not None:
        out["thing_arn"] = data["thingArn"]
    if data.get("thingTypeName") is not None:
        out["thing_type_name"] = data["thingTypeName"]
    if data.get("attributes") is not None:
        import capo_iot.types.attributes

        out["attributes"] = capo_iot.types.attributes._deserialize_json(
            data["attributes"]
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    if data.get("billingGroupName") is not None:
        out["billing_group_name"] = data["billingGroupName"]
    return out
