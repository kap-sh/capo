"""Generated from Smithy shape ``com.amazonaws.iot#ThingAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.attributes
    import capo_iot.types.thing_arn
    import capo_iot.types.thing_name
    import capo_iot.types.thing_type_name
    import capo_iot.types.version


class ThingAttribute(TypedDict, closed=True):
    thing_name: NotRequired["capo_iot.types.thing_name.ThingName"]
    """<p>The name of the thing.</p>"""
    thing_type_name: NotRequired["capo_iot.types.thing_type_name.ThingTypeName"]
    """<p>The name of the thing type, if the thing has been associated with a type.</p>"""
    thing_arn: NotRequired["capo_iot.types.thing_arn.ThingArn"]
    """<p>The thing ARN.</p>"""
    attributes: NotRequired["capo_iot.types.attributes.Attributes"]
    """<p>A list of thing attributes which are name-value pairs.</p>"""
    version: "capo_iot.types.version.Version"
    """<p>The version of the thing record in the registry.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThingAttribute:
    out: ThingAttribute = {}  # type: ignore[typeddict-item]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    if data.get("thingTypeName") is not None:
        out["thing_type_name"] = data["thingTypeName"]
    if data.get("thingArn") is not None:
        out["thing_arn"] = data["thingArn"]
    if data.get("attributes") is not None:
        import capo_iot.types.attributes

        out["attributes"] = capo_iot.types.attributes._deserialize_json(
            data["attributes"]
        )
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = 0
    return out
