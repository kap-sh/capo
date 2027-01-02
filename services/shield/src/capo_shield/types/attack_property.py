"""Generated from Smithy shape ``com.amazonaws.shield#AttackProperty``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_shield.types.attack_layer
    import capo_shield.types.attack_property_identifier
    import capo_shield.types.long
    import capo_shield.types.top_contributors
    import capo_shield.types.unit


class AttackProperty(TypedDict, closed=True):
    attack_layer: NotRequired["capo_shield.types.attack_layer.AttackLayer"]
    """<p>The type of Shield event that was observed. <code>NETWORK</code> indicates layer 3 and layer 4 events and <code>APPLICATION</code> indicates layer 7 events.</p> <p>For infrastructure layer events (L3 and L4 events), you can view metrics for top contributors in Amazon CloudWatch metrics. For more information, see <a href="https://docs.aws.amazon.com/waf/latest/developerguide/monitoring-cloudwatch.html#set-ddos-alarms">Shield metrics and alarms</a> in the <i>WAF Developer Guide</i>. </p>"""
    attack_property_identifier: NotRequired[
        "capo_shield.types.attack_property_identifier.AttackPropertyIdentifier"
    ]
    """<p>Defines the Shield event property information that is provided. The <code>WORDPRESS_PINGBACK_REFLECTOR</code> and <code>WORDPRESS_PINGBACK_SOURCE</code> values are valid only for WordPress reflective pingback events.</p>"""
    top_contributors: NotRequired["capo_shield.types.top_contributors.TopContributors"]
    """<p>Contributor objects for the top five contributors to a Shield event. A contributor is a source of traffic that Shield Advanced identifies as responsible for some or all of an event.</p>"""
    unit: NotRequired["capo_shield.types.unit.Unit"]
    """<p>The unit used for the <code>Contributor</code> <code>Value</code> property. </p>"""
    total: "capo_shield.types.long.Long"
    """<p>The total contributions made to this Shield event by all contributors.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AttackProperty:
    out: AttackProperty = {}  # type: ignore[typeddict-item]
    if data.get("AttackLayer") is not None:
        import capo_shield.types.attack_layer

        out["attack_layer"] = capo_shield.types.attack_layer._deserialize_aws_json_1_1(
            data["AttackLayer"]
        )
    if data.get("AttackPropertyIdentifier") is not None:
        import capo_shield.types.attack_property_identifier

        out["attack_property_identifier"] = (
            capo_shield.types.attack_property_identifier._deserialize_aws_json_1_1(
                data["AttackPropertyIdentifier"]
            )
        )
    if data.get("TopContributors") is not None:
        import capo_shield.types.top_contributors

        out["top_contributors"] = (
            capo_shield.types.top_contributors._deserialize_aws_json_1_1(
                data["TopContributors"]
            )
        )
    if data.get("Unit") is not None:
        import capo_shield.types.unit

        out["unit"] = capo_shield.types.unit._deserialize_aws_json_1_1(data["Unit"])
    if data.get("Total") is not None:
        out["total"] = data["Total"]
    else:
        out["total"] = 0
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AttackProperty:
    out: AttackProperty = {}  # type: ignore[typeddict-item]
    if data.get("AttackLayer") is not None:
        import capo_shield.types.attack_layer

        out["attack_layer"] = capo_shield.types.attack_layer._deserialize_cbor(
            data["AttackLayer"]
        )
    if data.get("AttackPropertyIdentifier") is not None:
        import capo_shield.types.attack_property_identifier

        out["attack_property_identifier"] = (
            capo_shield.types.attack_property_identifier._deserialize_cbor(
                data["AttackPropertyIdentifier"]
            )
        )
    if data.get("TopContributors") is not None:
        import capo_shield.types.top_contributors

        out["top_contributors"] = capo_shield.types.top_contributors._deserialize_cbor(
            data["TopContributors"]
        )
    if data.get("Unit") is not None:
        import capo_shield.types.unit

        out["unit"] = capo_shield.types.unit._deserialize_cbor(data["Unit"])
    if data.get("Total") is not None:
        out["total"] = data["Total"]
    else:
        out["total"] = 0
    return out
